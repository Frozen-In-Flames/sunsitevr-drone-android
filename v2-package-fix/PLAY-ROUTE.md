# Play route
Current Play upload key is App Inventor key (SHA256 E2:6D:B4:96:81:48:6C:16:81:56:0E:B3:6B:C6:C1:FC:7A:E6:30:B8:D3:B5:D8:3D:04:69:CA:35:1E:A5:41:1C), private key in App Inventor account.
Option A (no reset): App Inventor Settings > Download Keystore, re-sign SunSiteVRDrone-v2-unsigned-equivalent with that key, upload internal.
Option B (reset): Play Console > Setup > App integrity > App signing > Request upload key reset, upload upload_certificate.pem, wait approval, then upload SunSiteVRDrone-v2.aab to internal testing, promote after v1 review.
