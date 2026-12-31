
from django.conf import settings                
from django.db import models


class Conference(models.Model):
	name = models.CharField(max_length=200, unique=True)

	def __str__(self):
		return self.name


class Committee(models.Model):
	conference = models.ForeignKey(
		Conference,
		on_delete=models.CASCADE,
		related_name='committees',
	)
	name = models.CharField(max_length=200)
	chairs = models.ManyToManyField(
	 settings.AUTH_USER_MODEL,
	 related_name='committees_chairing',
	 blank=True,
	 help_text='Users who act as chairs for this committee'
	)
	delegates = models.ManyToManyField(
	 settings.AUTH_USER_MODEL,
	 related_name='committees_delegating',
	 blank=True,
	 help_text='Users who are delegates in this committee'
	)

	def __str__(self):
		return self.name


class Delegation(models.Model):
	name = models.CharField(max_length=200, help_text='e.g., United States, France, Red Cross')
	committee = models.ForeignKey(
	 Committee,
	 on_delete=models.CASCADE,
	 related_name='delegations',
	 help_text='Committee this delegation belongs to'
	)
	members = models.ManyToManyField(
	 settings.AUTH_USER_MODEL,
	 related_name='delegations',
	 blank=True,
	 help_text='Users assigned to this delegation'
	)
	created_at = models.DateTimeField(auto_now_add=True)
 
	class Meta:
		ordering = ['name']
		unique_together = ['name', 'committee']
 
	def __str__(self):
		return f"{self.name} ({self.committee.name})"


class RollCallSession(models.Model):
	committee = models.ForeignKey(Committee, on_delete=models.CASCADE, related_name='roll_calls')
	created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
	started_at = models.DateTimeField(auto_now_add=True)
	closed = models.BooleanField(default=False)

	def __str__(self):
		return f"Roll call for {self.committee.name} @ {self.started_at:%Y-%m-%d %H:%M}"


class Attendance(models.Model):
	STATUS_PRESENT = 'present'
	STATUS_PRESENT_VOTING = 'present_voting'
	STATUS_ABSENT = 'absent'

	STATUS_CHOICES = [
	 (STATUS_PRESENT, 'Present'),
	 (STATUS_PRESENT_VOTING, 'Present and Voting'),
	 (STATUS_ABSENT, 'Absent'),
	]

	session = models.ForeignKey(RollCallSession, on_delete=models.CASCADE, related_name='attendances')
	user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_ABSENT)
	notes = models.TextField(blank=True)

	class Meta:
		unique_together = ('session', 'user')

	def __str__(self):
		return f"{self.user.username}: {self.status}"


class SpeakerListEntry(models.Model):
	committee = models.ForeignKey(Committee, on_delete=models.CASCADE, related_name='speaker_list')
	delegate = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='speaker_list_entries')
	position = models.PositiveIntegerField(default=0)

	class Meta:
		ordering = ['position', 'id']
		unique_together = ('committee', 'delegate')


class CrisisUpdate(models.Model):
	committee = models.ForeignKey(Committee, on_delete=models.CASCADE, related_name='crisis_updates')
	message = models.TextField()
	created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['-created_at']


class CommitteeDocument(models.Model):
	committee = models.ForeignKey(Committee, on_delete=models.CASCADE, related_name='documents')
	title = models.CharField(max_length=200)
	description = models.TextField(blank=True)
	file = models.FileField(upload_to='committee_documents/')
	uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
	uploaded_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['-uploaded_at']


class VoteQuestion(models.Model):
	VOTE_SUBSTANTIAL = 'substantial'
	VOTE_MAJORITY = 'majority'
	VOTE_TYPES = [(VOTE_SUBSTANTIAL, 'Substantial'), (VOTE_MAJORITY, 'Majority')]
	committee = models.ForeignKey(Committee, on_delete=models.CASCADE, related_name='vote_questions')
	question = models.CharField(max_length=300)
	vote_type = models.CharField(max_length=20, choices=VOTE_TYPES, default=VOTE_MAJORITY)
	open = models.BooleanField(default=True)
	created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
	created_at = models.DateTimeField(auto_now_add=True)


class Vote(models.Model):
	CHOICES = [('yes', 'Yes'), ('no', 'No'), ('abstain', 'Abstain')]
	question = models.ForeignKey(VoteQuestion, on_delete=models.CASCADE, related_name='votes')
	delegate = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
	choice = models.CharField(max_length=10, choices=CHOICES)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		unique_together = ('question', 'delegate')


