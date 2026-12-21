
[app]
title = Дневник Pro
package.name = diarypro
package.domain = org.diarypro
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,json,db,ttf,atlas
version = 3.3.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

# Android
android.permissions =
android.api = 35
android.minapi = 24
android.ndk = 27c
android.ndk_api = 24
android.archs = arm64-v8a
android.allow_backup = True
android.enable_androidx = True
android.accept_sdk_license = True

# Сборка через SDL2 / Kivy
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 1
