Mosquito Mission - Android Studio project (v0.2.2)

1. Unzip this to C:\dev so you get C:\dev\MosquitoMission-android\MosquitoMission
   (not inside OneDrive).
2. In Android Studio: File > Open, and pick the INNER folder
   C:\dev\MosquitoMission-android\MosquitoMission (the one with settings.gradle).
3. Wait for Gradle sync to finish. Ignore the AGP Upgrade Assistant.
4. Build > Generate App Bundles or APKs > Generate APKs, then click "locate".
   The file is MosquitoMission_V0.2.2.apk.
5. Send it to your phone, allow "Install unknown apps", and if Play Protect
   warns: More details > Install anyway.

The game itself is app/src/main/assets/index.html (same file as the website).
To update: replace that file, bump versionCode and versionName in app/build.gradle,
then File > Sync Project with Gradle Files and build again.
