[app]
title = غراب
package.name = app_dc543869073d
package.domain = org.abomzlom
version = 1.0.0
source.dir = .
source.include_exts = py,html,css,js,json,txt,png,jpg,jpeg,kv,atlas,ttf,otf,whl
icon.filename = icon/icon.png
presplash.filename = %(source.dir)s/presplash.jpg
android.presplash_color = #F4F5F7
requirements = python3,kivy,numpy,requests==2.33.1
orientation = portrait
fullscreen = 0
p4a.branch = develop
android.api = 33
android.minapi = 24
android.ndk = 28c
android.archs = arm64-v8a,armeabi-v7a
android.permissions = android.permission.INTERNET,android.permission.ACCESS_NETWORK_STATE,android.permission.POST_NOTIFICATIONS,android.permission.VIBRATE,android.permission.WAKE_LOCK,android.permission.READ_MEDIA_IMAGES,android.permission.READ_MEDIA_VIDEO,android.permission.READ_MEDIA_AUDIO,android.permission.READ_MEDIA_VISUAL_USER_SELECTED,android.permission.READ_EXTERNAL_STORAGE,android.permission.WRITE_EXTERNAL_STORAGE,android.permission.FOREGROUND_SERVICE,android.permission.FOREGROUND_SERVICE_DATA_SYNC,android.permission.RECEIVE_BOOT_COMPLETED
services = background:services/background_service.py:foreground:sticky:foregroundServiceType=dataSync

[buildozer]

