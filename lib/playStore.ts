import { Platform } from 'react-native';

// Google Play listing for the Android app.
export const PLAY_STORE_BASE_URL = 'https://play.google.com/store/apps/details?id=in.maamitra.app';

// Where a web visitor came from, worked out ONCE when the bundle loads.
// It has to happen at load time: expo-router redirects `/` to `/welcome`
// and the query string (utm_source, fbclid) is gone by the time the
// welcome screen renders.
//   ?utm_source=xyz        -> "xyz"     (set by us on ad / campaign links)
//   ?fbclid=...            -> "meta_ad" (Meta adds this to Facebook/Instagram ad clicks)
//   referrer facebook/insta -> "meta"
//   anything else          -> "website"
const landingSource: string = (() => {
  if (Platform.OS !== 'web' || typeof window === 'undefined') return 'app';
  try {
    const params = new URLSearchParams(window.location.search);
    const utm = (params.get('utm_source') || '').replace(/[^\w.-]/g, '').slice(0, 40);
    if (utm) return utm;
    if (params.has('fbclid')) return 'meta_ad';
    if (typeof document !== 'undefined' && /facebook|instagram/i.test(document.referrer)) return 'meta';
  } catch {
    // URLSearchParams / document unavailable: fall through to the default.
  }
  return 'website';
})();

// Play Store link carrying an install referrer, so Play Console
// (Statistics -> User acquisition, by "UTM source") shows which installs
// came from the website and from ads.
export function playStoreUrl(medium: string = 'landing'): string {
  const referrer = `utm_source=${landingSource}&utm_medium=${medium}`;
  return `${PLAY_STORE_BASE_URL}&referrer=${encodeURIComponent(referrer)}`;
}

// The app is Android-only, so a Google Play button is a dead end on an
// iPhone / iPad browser. Used to hide download CTAs there.
export function isIOSWeb(): boolean {
  if (Platform.OS !== 'web' || typeof navigator === 'undefined') return false;
  const ua = navigator.userAgent || '';
  // iPadOS 13+ reports itself as "Macintosh" but has touch points.
  return /iPhone|iPad|iPod/i.test(ua) || (/Macintosh/i.test(ua) && (navigator as any).maxTouchPoints > 1);
}
