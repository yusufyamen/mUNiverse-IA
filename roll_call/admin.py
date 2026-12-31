
from django.contrib import admin                
from .models import Conference, Committee, Delegation, RollCallSession, Attendance, SpeakerListEntry, CrisisUpdate, VoteQuestion, Vote


@admin.register(Conference)
class ConferenceAdmin(admin.ModelAdmin):
	list_display = ('name',)


@admin.register(Committee)
class CommitteeAdmin(admin.ModelAdmin):
	list_display = ('name', 'conference')
	list_filter = ('conference',)
	filter_horizontal = ('chairs', 'delegates')                                            


@admin.register(Delegation)
class DelegationAdmin(admin.ModelAdmin):
	list_display = ('name', 'committee', 'member_count')
	list_filter = ('committee',)
	filter_horizontal = ('members',)
	search_fields = ('name',)
 
	def member_count(self, obj):
		return obj.members.count()
	member_count.short_description = 'Members'


@admin.register(RollCallSession)
class RollCallSessionAdmin(admin.ModelAdmin):
	list_display = ('committee', 'created_by', 'started_at', 'closed')
	list_filter = ('committee', 'closed')


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
	list_display = ('session', 'user', 'status')
	list_filter = ('status',)
