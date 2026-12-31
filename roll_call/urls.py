
from django.urls import path                
from . import views
from . import focused_views

app_name = 'roll_call'

urlpatterns = [
    path('', views.committees, name='committees'),                   
    path('committee/<int:committee_id>/workspace/', focused_views.committee_workspace, name='workspace'),
    path('committee/<int:committee_id>/speaker-list/', focused_views.speaker_manage, name='speaker_list'),
    path('committee/<int:committee_id>/crisis-update/', focused_views.crisis_update, name='crisis_update'),
    path('committee/<int:committee_id>/documents/', focused_views.document_upload, name='documents'),
    path('committee/<int:committee_id>/vote/', focused_views.vote_create, name='vote_create'),
    path('vote/<int:question_id>/cast/', focused_views.vote_cast, name='vote_cast'),
    path('vote/<int:question_id>/close/', focused_views.vote_close, name='vote_close'),
    path('conferences/create/', views.create_conference, name='create_conference'),
    path('create/', views.create_committee, name='create_committee'),                        
    path('committee/<int:committee_id>/start/', views.start_roll_call, name='start_roll_call'),                 
    path('committee/<int:committee_id>/assign/', views.assign_chairs, name='assign_chairs'),                 
    path('committee/<int:committee_id>/assign-delegates/', views.assign_delegates, name='assign_delegates'),                    
    path('committee/<int:committee_id>/delegations/', views.manage_delegations, name='manage_delegations'),                      
    path('delegation/<int:delegation_id>/assign/', views.assign_delegation_members, name='assign_delegation_members'),                             
    path('delegation/<int:delegation_id>/delete/', views.delete_delegation, name='delete_delegation'),                     
    path('committee/<int:committee_id>/sessions/', views.sessions_list, name='sessions_list'),                      
    path('session/<int:session_id>/', views.session_detail, name='session_detail'),                 
    path('session/<int:session_id>/close/', views.close_session, name='close_session'),                 
    path('session/<int:session_id>/delete/', views.delete_session, name='delete_session'),                  
]

