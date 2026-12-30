# AdMob — SunSiteVR Drone (apps revenue)

Account: contact@sunsitevr.com (created Dec 30, 2026; under review).
- App ID: ca-app-pub-8552139008062584~7990261807
- Banner unit: ca-app-pub-8552139008062584/2317676450
- Interstitial unit: ca-app-pub-8552139008062584/9737594327

Blockers to earning:
1. Payment information missing in AdMob (payee/tax/bank, Mohammad handles SunSiteVR financial accounting, secure entry only) — ad units are not serving.
2. MIT App Inventor has no native AdMob component. Integration requires importing a maintained AdMob .aix extension into SunSiteVRDrone3, setting the App ID in manifest/project properties as the extension requires, adding banner load/show blocks (test IDs first), and rebuilding.
3. Play declarations must change in the same release: Ads = Yes, Advertising ID = Yes, Data safety add Device or other IDs collected/shared for advertising, privacy policy update.
4. Link the AdMob app to the Play listing after v1 publication; add app-ads.txt / privacy messaging as required.

Do not ship ads in the v1 review bundle; ship as a later production update after v1 review completes and payment info is in.
