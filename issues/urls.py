from django.urls import path
from issues import views

urlpatterns =[
    path("reporters/",views.reporter_view,name="reporter_list"),
    path("reporters/<int:id>/", views.reporter_view, name="reporter-detail"),

    path("issues/",views.issues_view, name="issues_list"),
    path("issues/?id",views.issues_view,name="issues-details"),
    path("issues/?status",views.issues_view,name="issues-details")
]