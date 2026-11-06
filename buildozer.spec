[app]

title = Xenon Audio Equalizer
package.name = xenon_audio_eq
package.domain = org.xenon
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
source.exclude_exts = spec
source.exclude_dirs = tests,bin,venv,__pycache__,.git,.idea,.vscode
version = 1.0.0
requirements = python3,kivy,kivymd,pyjnius,numpy
orientation = portrait
osx.category = public.app-category.music
osx.info.plist = 

fullscreen = 1

android.permissions = RECORD_AUDIO,MODIFY_AUDIO_SETTINGS,FOREGROUND_SERVICE
android.archs = arm64-v8a
android.api = 33
android.minapi = 21
android.sdk = 33
android.ndk = 25b
android.private_storage = True
android.allow_backup = True
android.gradle_dependencies = 
android.enable_androidx = True
android.gradle_repositories = google,mavenCentral
android.use_custom_gradle_template = False
android.gradle_template = 
android.manifest_template = android_manifest.xml 
android.activity_class_name = org.kivy.android.PythonActivity
android.services = 
android.p4a_rev = 
android.presplash = 
android.icon = icon.png 
android.theme = @android:style/Theme.NoTitleBar.Fullscreen
android.manifest.placeholders = 
android.add_manifest_placeholders = 
android.add_manifest = 
android.add_src = 
android.add_jars = 
android.add_aars = 
android.add_resources = 
android.add_assets = 
android.copy_libs = 1
android.arch = arm64-v8a

ios.kivy_ios_url = https://github.com/kivy/kivy-ios
ios.kivy_ios_branch = master
ios.ios_deploy_url = https://github.com/kivy/ios-deploy
ios.ios_deploy_branch = master
ios.codesign.allowed = false
ios.debug = 1
ios.info.plist = 

[buildozer]

log_level = 2
warn_on_root = 1

[profile]