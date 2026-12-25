[app]
title = Partner Auto
package.name = partnerauto
package.domain = org.partner
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = hostpython3==3.11.9,python3==3.11.9,kivy==2.3.0,pyjnius
orientation = landscape
fullscreen = 1
android.permissions = INTERNET
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
