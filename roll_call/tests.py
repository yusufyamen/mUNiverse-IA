from django.test import TestCase               
from django.contrib.auth import get_user_model               
from .models import Conference, Committee, RollCallSession, Attendance


class RollCallModelTests(TestCase):
	def setUp(self):
		User = get_user_model()
		self.user = User.objects.create_user(username='chair', password='pass')
		conference = Conference.objects.create(name='Test Conference')
		self.committee = Committee.objects.create(conference=conference, name='GA1')

	def test_create_session_and_attendance(self):
		session = RollCallSession.objects.create(committee=self.committee, created_by=self.user)
		att = Attendance.objects.create(session=session, user=self.user, status=Attendance.STATUS_PRESENT)
		self.assertEqual(session.attendances.count(), 1)
		self.assertEqual(att.status, Attendance.STATUS_PRESENT)
