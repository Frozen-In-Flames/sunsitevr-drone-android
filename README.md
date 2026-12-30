# SunSiteVR Drone — Android (MIT App Inventor) v2.0

Phone as drone sensor payload and Bluetooth ground station. Package `appinventor.ai_arieshilton2000.SunSiteVRDrone3`, versionCode 2, versionName 2.0, AndroidMinSdk 24.

## v2 features
- Live telemetry: GPS lat/lon/altitude/accuracy/speed, accelerometer X/Y/Z, orientation azimuth/pitch/roll, 1s Clock.
- Bluetooth control: CONNECT BLUETOOTH DRONE picker (paired AddressesAndNames), DISCONNECT, ARM / DISARM / TAKEOFF / HOVER / LAND / RETURN TO LAUNCH (RTL) buttons sending newline-terminated text commands over BluetoothClient.SendText, guarded by IsConnected with on-screen status if not connected. Custom command TextBox + SEND COMMAND.
- Telemetry log/export: every Clock tick appends telemetry to a global log, persisted to TinyDB (`telemetry_log`); EXPORT saves `/SunSiteVRTelemetry.csv` via File.SaveFile and opens Sharing share sheet; CLEAR LOG resets.
- Camera: CAMERA / PHOTOGRAMMETRY TakePicture, AfterPicture status.
- Maps: OPEN MAP AT GPS launches `geo:lat,lon?z=18&q=lat,lon(SunSiteVR Drone)` via ActivityStarter.
- Speech: SPEAK TELEMETRY (TextToSpeech), VOICE COMMAND (SpeechRecognizer fills command box; user taps SEND COMMAND to transmit, no auto-send of recognized speech).

## Build / Play route
Import `SunSiteVRDrone-v2.aia` into the existing SunSiteVRDrone3 App Inventor project account (arieshilton2000@gmail.com) so the package stays `appinventor.ai_arieshilton2000.SunSiteVRDrone3`; confirm Project Properties Publishing AndroidMinSdk = 24, versionCode 2 / 2.0, then Build AAB + APK. Upload AAB to Play internal testing first (app 4976305772232920374), then production update only after the v1 production review completes, to avoid restarting review.

## AdMob
Not integrated in the .aia: App Inventor has no native AdMob component; a maintained AdMob .aix extension must be imported and wired with the IDs in ADMOB.md. AdMob payment information is also still missing, so ad units are not serving. Play declarations must change with ads (Ads = Yes, Advertising ID = Yes, Data safety device IDs, privacy policy update).

## Limits
Commands are text protocol for a Bluetooth serial drone/controller that accepts ARM/DISARM/TAKEOFF/HOVER/LAND/RTL lines; no flight-controller firmware is included and no real drone flight is claimed. App Inventor exposes no LiDAR/sonar; LiDAR is in the native iOS Swift version.

Copyright 2026 SunSiteVR LLC / Aries Hilton.
