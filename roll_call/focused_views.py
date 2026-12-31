
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from .models import (
    Committee,
    CommitteeDocument,
    CrisisUpdate,
    SpeakerListEntry,
    Vote,
    VoteQuestion,
)


def _committee_for(request, committee_id):
    committee = get_object_or_404(
        Committee.objects.prefetch_related('chairs', 'delegates'),
        pk=committee_id,
    )
    is_secgen = request.user.groups.filter(name='Secretary Generals').exists()
    if request.user.is_superuser or is_secgen or request.user in committee.chairs.all() or request.user in committee.delegates.all():
        return committee
    raise PermissionDenied('You are not a member of this committee.')


def _chair_required(request, committee):
    if not (request.user.is_superuser or request.user in committee.chairs.all()):
        raise HttpResponseForbidden('Only a committee chair can perform this action.')


@login_required
def committee_workspace(request, committee_id):
    committee = _committee_for(request, committee_id)
    vote_questions = committee.vote_questions.order_by('-created_at')
    vote_results = {}
    for question in vote_questions:
        yes = question.votes.filter(choice='yes').count()
        no = question.votes.filter(choice='no').count()
        abstain = question.votes.filter(choice='abstain').count()
        decisive_votes = yes + no
        if question.vote_type == 'substantial':
            passed = decisive_votes > 0 and yes / decisive_votes >= (2 / 3)
        else:
            passed = decisive_votes > 0 and yes > no
        vote_results[question.id] = {
            'yes': yes,
            'no': no,
            'abstain': abstain,
            'passed': passed,
        }
    return render(request, 'roll_call/workspace.html', {
        'committee': committee,
        'speaker_list': committee.speaker_list.select_related('delegate'),
        'documents': committee.documents.select_related('uploaded_by'),
        'vote_questions': vote_questions,
        'vote_results': vote_results,
        'crisis_updates': committee.crisis_updates.select_related('created_by'),
    })


@login_required
def speaker_manage(request, committee_id):
    committee = _committee_for(request, committee_id)
    _chair_required(request, committee)
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'add':
            delegate = get_object_or_404(committee.delegates, pk=request.POST.get('delegate'))
            SpeakerListEntry.objects.get_or_create(
                committee=committee,
                delegate=delegate,
                defaults={'position': committee.speaker_list.count()},
            )
        elif action == 'remove':
            SpeakerListEntry.objects.filter(committee=committee, pk=request.POST.get('entry_id')).delete()
        elif action == 'reorder':
            ordered = []
            for entry_id in request.POST.getlist('entry_ids'):
                position = request.POST.get(f'position_{entry_id}', '')
                if position.isdigit():
                    ordered.append((int(position), entry_id))
            for position, entry_id in sorted(ordered):
                SpeakerListEntry.objects.filter(committee=committee, pk=entry_id).update(position=position)
    return redirect('roll_call:workspace', committee_id=committee.id)


@login_required
def crisis_update(request, committee_id):
    committee = _committee_for(request, committee_id)
    _chair_required(request, committee)
    if request.method == 'POST':
        message = request.POST.get('message', '').strip()
        if message:
            CrisisUpdate.objects.create(
                committee=committee,
                message=message,
                created_by=request.user,
            )
    return redirect('roll_call:workspace', committee_id=committee.id)


@login_required
def document_upload(request, committee_id):
    committee = _committee_for(request, committee_id)
    _chair_required(request, committee)
    if request.method == 'POST' and request.FILES.get('file'):
        CommitteeDocument.objects.create(
            committee=committee,
            title=request.POST.get('title', '').strip() or request.FILES['file'].name,
            description=request.POST.get('description', '').strip(),
            file=request.FILES['file'],
            uploaded_by=request.user,
        )
    return redirect('roll_call:workspace', committee_id=committee.id)


@login_required
def vote_create(request, committee_id):
    committee = _committee_for(request, committee_id)
    _chair_required(request, committee)
    if request.method == 'POST':
        VoteQuestion.objects.create(
            committee=committee,
            question=request.POST.get('question', '').strip(),
            vote_type=request.POST.get('vote_type', VoteQuestion.VOTE_MAJORITY),
            created_by=request.user,
        )
    return redirect('roll_call:workspace', committee_id=committee.id)


@login_required
def vote_cast(request, question_id):
    question = get_object_or_404(VoteQuestion.objects.select_related('committee'), pk=question_id)
    committee = _committee_for(request, question.committee_id)
    latest_attendance = request.user.attendance_set.filter(session__committee=committee).order_by('-session__started_at').first()
    eligible = latest_attendance and latest_attendance.status == 'present_voting'
    if request.method == 'POST' and question.open and eligible:
        Vote.objects.update_or_create(
            question=question,
            delegate=request.user,
            defaults={'choice': request.POST.get('choice', 'abstain')},
        )
    return redirect('roll_call:workspace', committee_id=committee.id)


@login_required
def vote_close(request, question_id):
    question = get_object_or_404(VoteQuestion.objects.select_related('committee'), pk=question_id)
    _chair_required(request, question.committee)
    if request.method == 'POST':
        question.open = False
        question.save(update_fields=['open'])
    return redirect('roll_call:workspace', committee_id=question.committee_id)


