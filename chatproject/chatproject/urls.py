"""
URL configuration for chatproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from chatapp.views import (SignupAPI , LoginAPI, LogoutAPI, CheckLoginAPI, GetAllUserAPI, CreatePrivateRoomAPI, PostMessageAPI, GetMessageAPI , NewSignup_API, NewLogin_API, NEW_Getallusers, createprivateroom)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/', SignupAPI.as_view(), name='Signup'),
    path('login/', LoginAPI.as_view(), name='login'),
    path('logout/', LogoutAPI.as_view(), name='logout'),
    path('checklogin/', CheckLoginAPI.as_view(), name='checklogin'),
    path('getallusers/', GetAllUserAPI.as_view(), name='getallusers'),
    path('createroom/', CreatePrivateRoomAPI.as_view(), name='createroom'),
    path('sendmessage/', PostMessageAPI.as_view(), name='sendmessage'),
    path('getmessage/<int:roomid>/', GetMessageAPI.as_view(), name='getmessage'),
    path('newsignup/', NewSignup_API.as_view(), name='newsignup'),
    path('newlogin/', NewLogin_API.as_view(), name='newlogin'),
    path('newgetallusers/', NEW_Getallusers.as_view(), name='newgetallusers'),
    path('createprivateroom/', createprivateroom.as_view(), name='createprivateroom'),
    # path('postmessage/<int:roomid>/', GetMessageAPI.as_view(), name='postmessage'),
]
