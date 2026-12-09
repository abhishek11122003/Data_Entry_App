[app]

title = Data Entry App
package.name = dataentryapp
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,json,kv

version = 1.0

requirements = python3,kivy,kivymd

orientation = portrait

fullscreen = 0

android.permissions = INTERNET

android.api = 33
android.minapi = 21

[buildozer]

log_level = 2
warn_on_root = 1
