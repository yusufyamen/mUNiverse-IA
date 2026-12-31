from django.shortcuts import render, get_object_or_404, redirect  
from django.http import HttpResponseForbidden  
from .models import Committee, RollCallSession, Attendance 
from django.contrib.auth.decorators import login_required 
from django.contrib import messages 


def _user_can_take_roll(user):
	
	if not user.is_authenticated:
		return False
	try:
		in_group = user.groups.filter(name__in=['Secretary Generals', 'Chairs']).exists()
	except Exception:
		in_group = False
	profile = getattr(user, 'profile', None)
	has_profile_role = profile and profile.role in ['secretary_general', 'chair']
	return user.is_superuser or in_group or has_profile_role


def _is_secgen(user):
	
	if not user.is_authenticated:
		return False
	try:
		in_sec_group = user.groups.filter(name__in=['Secretary Generals']).exists()
	except Exception:
		in_sec_group = False
	profile = getattr(user, 'profile', None)
	return user.is_superuser or in_sec_group or (profile and profile.role == 'secretary_general')


def _is_chair_of(user, committee):
	
	if not user.is_authenticated:
		return False
	if user.is_superuser:
		return True
	try:
		return committee.chairs.filter(pk=user.pk).exists()
	except Exception:
		return False


def _display_user_name(user):
	
	if not user:
		return ''
	full_name = user.get_full_name().strip()
	return full_name or user.username


def committees(request):
	
	qs = Committee.objects.select_related('conference').all()
	
	user = request.user
	is_secgen = False
	show_rollcall = False
	if user.is_authenticated:
		try:
			in_sec_group = user.groups.filter(name__in=['Secretary Generals']).exists()
			in_chair_group = user.groups.filter(name__in=['Chairs']).exists()
		except Exception:
			in_sec_group = False
			in_chair_group = False
		profile = getattr(user, 'profile', None)
		is_secgen = user.is_superuser or in_sec_group or (profile and profile.role == 'secretary_general')
		show_rollcall = user.is_superuser or in_sec_group or in_chair_group or (profile and profile.role in ['secretary_general', 'chair'])
		if not is_secgen and in_chair_group:
			qs = qs.filter(chairs=user)

	sessions_map = {}
	active_sessions_map = {}
	for cobj in qs:
		sessions_map[cobj.id] = list(cobj.roll_calls.order_by('-started_at')[:5])
		active_sessions_map[cobj.id] = cobj.roll_calls.filter(closed=False).exists()

	return render(request, 'roll_call/committees.html', {
		'committees': qs,
		'is_secgen': is_secgen,
		'show_rollcall': show_rollcall,
		'recent_sessions': sessions_map,
		'active_sessions': active_sessions_map,
	})


@login_required
def assign_chairs(request, committee_id):
	
	user = request.user
	try:
		in_group = user.groups.filter(name__in=['Secretary Generals']).exists()
	except Exception:
		in_group = False
	profile = getattr(user, 'profile', None)
	has_profile_role = profile and profile.role == 'secretary_general'
	if not (user.is_superuser or in_group or has_profile_role):
		return HttpResponseForbidden('Not authorized')

	committee = get_object_or_404(Committee, pk=committee_id)
	
	from django.contrib.auth import get_user_model 
	User = get_user_model()
	users = User.objects.filter(
		groups__name='Chairs',
		is_superuser=False,
	).order_by('username').distinct()

	if request.method == 'POST':
		selected = request.POST.getlist('chairs')
		committee.chairs.set(selected)
		messages.success(request, 'Chairs updated')
		return redirect('roll_call:committees')

	return render(request, 'roll_call/assign_chairs.html', {'committee': committee, 'users': users})


@login_required
def start_roll_call(request, committee_id):
	
	committee = get_object_or_404(Committee, pk=committee_id)
	
	if not (_is_secgen(request.user) or _is_chair_of(request.user, committee)):
		return HttpResponseForbidden('Not authorized')

	session = RollCallSession.objects.create(
		committee=committee,
		created_by=request.user
	)
	messages.success(request, 'Roll call started')
	return redirect('roll_call:session_detail', session_id=session.id)


@login_required
def session_detail(request, session_id):
	session = get_object_or_404(RollCallSession, pk=session_id)
	user = request.user
	is_delegate = user.is_authenticated and session.committee.delegates.filter(pk=user.pk).exists()
	if not (_is_secgen(user) or _is_chair_of(user, session.committee) or is_delegate):
		return HttpResponseForbidden('Not authorized')

	users = session.committee.delegates.order_by('username')

	if request.method == 'POST':
		
		if session.closed:
			messages.error(request, 'This session is closed and cannot be edited.')
			return redirect('roll_call:session_detail', session_id=session.id)
		
		for u in users:
			key = f'attendance_{u.id}'
			status = request.POST.get(key)
			if status:
				att, _ = Attendance.objects.get_or_create(session=session, user=u)
				att.status = status
				
				notes_key = f'attendance_notes_{u.id}'
				notes = request.POST.get(notes_key, '').strip()
				att.notes = notes
				att.save()
		messages.success(request, 'Attendance updated')
		return redirect('roll_call:session_detail', session_id=session.id)

	attendances = {a.user_id: a for a in session.attendances.all()}
	
	
	saved_count = session.attendances.count()
	saved_list = session.attendances.select_related('user').all()
	can_edit = _is_secgen(user) or _is_chair_of(user, session.committee)
	return render(request, 'roll_call/session_detail.html', {
		'session': session,
		'users': users,
		'attendances': attendances,
		'saved_attendance_count': saved_count,
		'saved_attendance_list': saved_list,
		'can_edit_sessions': can_edit,
	})


@login_required
def assign_delegates(request, committee_id):
	
	
	user = request.user
	try:
		in_group = user.groups.filter(name__in=['Secretary Generals']).exists()
	except Exception:
		in_group = False
	profile = getattr(user, 'profile', None)
	has_profile_role = profile and profile.role == 'secretary_general'
	if not (user.is_superuser or in_group or has_profile_role):
		return HttpResponseForbidden('Not authorized')

	committee = get_object_or_404(Committee, pk=committee_id)
	
	from django.contrib.auth import get_user_model 
	User = get_user_model()
	users = User.objects.filter(
		groups__name='Delegates',
		is_superuser=False,
	).order_by('username').distinct()

	if request.method == 'POST':
		selected = request.POST.getlist('delegates')
		committee.delegates.set(selected)
		messages.success(request, 'Delegates updated')
		return redirect('roll_call:committees')

	return render(request, 'roll_call/assign_delegates.html', {'committee': committee, 'users': users})


@login_required
def close_session(request, session_id):
	
	session = get_object_or_404(RollCallSession, pk=session_id)
	if not _user_can_take_roll(request.user):
		return HttpResponseForbidden('Not authorized')
	session.closed = True
	session.save()
	messages.success(request, 'Roll call closed')
	return redirect('roll_call:session_detail', session_id=session.id)


@login_required
def delete_session(request, session_id):
	
	session = get_object_or_404(RollCallSession, pk=session_id)
	committee = session.committee
	user = request.user
	if not (_is_secgen(user) or _is_chair_of(user, committee)):
		return HttpResponseForbidden('Not authorized')

	if request.method == 'POST':
		sid = session.id
		session.delete()
		messages.success(request, f'Deleted session {sid}')
		return redirect('roll_call:sessions_list', committee_id=committee.id)

	return render(request, 'roll_call/delete_session_confirm.html', {
		'session': session,
		'committee': committee,
	})


@login_required
def sessions_list(request, committee_id):
	
	committee = get_object_or_404(Committee, pk=committee_id)

	user = request.user
	
	if not (_is_secgen(user) or _is_chair_of(user, committee) or committee.delegates.filter(pk=user.pk).exists()):
		return HttpResponseForbidden('Not authorized')

	qs = RollCallSession.objects.filter(committee=committee).select_related('created_by').prefetch_related('attendances').order_by('-started_at')

	status = request.GET.get('status', 'all')
	if status == 'open':
		qs = qs.filter(closed=False)
	elif status == 'closed':
		qs = qs.filter(closed=True)

	
	start = request.GET.get('start')
	end = request.GET.get('end')
	try:
		if start:
			qs = qs.filter(started_at__date__gte=start)
		if end:
			qs = qs.filter(started_at__date__lte=end)
	except Exception:
		pass

	can_edit = _is_secgen(user) or _is_chair_of(user, committee)
	return render(request, 'roll_call/sessions_list.html', {
		'committee': committee,
		'sessions': qs,
		'status_filter': status,
		'can_edit_sessions': can_edit,
	})


@login_required
def create_conference(request):
	if not _is_secgen(request.user):
		return HttpResponseForbidden('Only conference administrators can create conferences.')

	from .forms import ConferenceForm

	if request.method == 'POST':
		form = ConferenceForm(request.POST)
		if form.is_valid():
			conference = form.save()
			messages.success(request, f'Conference "{conference.name}" created successfully!')
			return redirect('roll_call:committees')
	else:
		form = ConferenceForm()

	return render(request, 'roll_call/create_conference.html', {'form': form})


@login_required
def create_committee(request):
	
	from .forms import CommitteeForm
	
	
	if not _is_secgen(request.user):
		return HttpResponseForbidden('Only Secretary Generals can create committees.')
	
	if request.method == 'POST':
		form = CommitteeForm(request.POST)
		if form.is_valid():
			committee = form.save(commit=False)
			committee.save()
			form.save_m2m()  
			messages.success(request, f'Committee "{committee.name}" created successfully!')
			return redirect('roll_call:committees')
	else:
		form = CommitteeForm()
	
	return render(request, 'roll_call/create_committee.html', {'form': form})


@login_required
def manage_delegations(request, committee_id):
	
	from .forms import DelegationForm
	from .models import Delegation
	from django.contrib.auth import get_user_model 
	
	committee = get_object_or_404(Committee, pk=committee_id)
	
	user = request.user
	
	
	if not (_is_secgen(user) or _is_chair_of(user, committee)):
		return HttpResponseForbidden('Not authorized to manage delegations for this committee.')
	
	
	delegations = Delegation.objects.filter(committee=committee).prefetch_related('members').order_by('name')
	
	
	if request.method == 'POST' and 'create_delegation' in request.POST:
		form = DelegationForm(request.POST)
		if form.is_valid():
			delegation = form.save()
			messages.success(request, f'Delegation "{delegation.name}" created successfully!')
			return redirect('roll_call:manage_delegations', committee_id=committee.id)
	else:
		form = DelegationForm(initial={'committee': committee})
	
	User = get_user_model()
	available_users = committee.delegates.all()
	
	return render(request, 'roll_call/manage_delegations.html', {
		'committee': committee,
		'delegations': delegations,
		'form': form,
		'available_users': available_users,
	})


@login_required
def assign_delegation_members(request, delegation_id):
	
	from .models import Delegation
	
	delegation = get_object_or_404(Delegation, pk=delegation_id)
	committee = delegation.committee
	user = request.user
	
	
	if not (_is_secgen(user) or _is_chair_of(user, committee)):
		return HttpResponseForbidden('Not authorized')
	
	if request.method == 'POST':
		selected = request.POST.getlist('members')
		delegation.members.set(selected)
		messages.success(request, f'Updated members for "{delegation.name}"')
		return redirect('roll_call:manage_delegations', committee_id=committee.id)
	
	available_users = committee.delegates.all()
	return render(request, 'roll_call/assign_delegation_members.html', {
		'delegation': delegation,
		'committee': committee,
		'available_users': available_users,
	})


@login_required
def delete_delegation(request, delegation_id):
	
	from .models import Delegation
	
	delegation = get_object_or_404(Delegation, pk=delegation_id)
	committee = delegation.committee
	user = request.user
	
	
	if not (_is_secgen(user) or _is_chair_of(user, committee)):
		return HttpResponseForbidden('Not authorized')
	
	if request.method == 'POST':
		delegation_name = delegation.name
		delegation.delete()
		messages.success(request, f'Deleted delegation "{delegation_name}"')
		return redirect('roll_call:manage_delegations', committee_id=committee.id)
	
	return render(request, 'roll_call/delete_delegation_confirm.html', {
		'delegation': delegation,
		'committee': committee,
	})



