# SunSiteVR Drone — Android (MIT App Inventor)

Phone as drone sensor payload, built in MIT App Inventor. Import `SunSiteVRDrone.aia` at ai2a.appinventor.mit.edu, then Build → Android App Bundle (.aab) / Android App (.apk).

## Components
LocationSensor (GPS), AccelerometerSensor, OrientationSensor, Camera, BluetoothClient, TinyDB, Notifier, Clock, Label/Button UI.

## Live telemetry
Initialize and START SENSORS enable location, accelerometer, and orientation sensors. The Clock timer joins GPS latitude/longitude/altitude/accuracy/speed, accelerometer X/Y/Z, and azimuth/pitch/roll into the telemetry label. CAMERA calls TakePicture; AfterPicture sets photogrammetry status.

## Limits
App Inventor does not expose LiDAR or sonar components. Camera photogrammetry is the route in this tool; LiDAR is in the native iOS Swift version.

## Source layout
- `SunSiteVRDrone.aia` — importable App Inventor project (YaVersion 240)
- `src/appinventor/ai_arieshilton2000/SunSiteVRDrone/Screen1.scm` — designer components
- `src/appinventor/ai_arieshilton2000/SunSiteVRDrone/Screen1.bky` — blocks
- `youngandroidproject/project.properties` — project properties

Copyright 2026 SunSiteVR LLC / Aries Hilton.
