import cv2, numpy as np
def fit(art, photo):
    s = cv2.SIFT_create(8000); k1, d1 = s.detectAndCompute(cv2.cvtColor(art, cv2.COLOR_BGR2GRAY), None); k2, d2 = s.detectAndCompute(cv2.cvtColor(photo, cv2.COLOR_BGR2GRAY), None)
    m = [a for a, b in cv2.BFMatcher().knnMatch(d1, d2, k=2) if a.distance < .72 * b.distance]
    H, inl = cv2.findHomography(np.float32([k1[x.queryIdx].pt for x in m]), np.float32([k2[x.trainIdx].pt for x in m]), cv2.RANSAC, 2.0)
    return H, int(inl.sum()), len(m)
def swap(ref_art, photo, new_art):
    """Put the new sign's wording into an existing listing photo. Only the pixels that differ between the two signs change, so screws, ties and edges stay."""
    H, good, n = fit(ref_art, photo); h, w = photo.shape[:2]
    diff = (np.abs(ref_art.astype(int) - new_art.astype(int)).max(2) > 24).astype(np.uint8) * 255
    diff[:20] = 0; diff[-20:] = 0; diff[:, :20] = 0; diff[:, -20:] = 0
    diff = cv2.dilate(diff, np.ones((13, 13), np.uint8)); diff[572:1222, 48:1952] = 255  # the whole white body, clear of the corner screws
    scale = np.sqrt(abs(np.linalg.det(H[:2, :2]))); blur = max(0.01, .42 / scale)
    art = cv2.GaussianBlur(new_art, (0, 0), blur) if scale < 1 else new_art
    warp = cv2.warpPerspective(art, H, (w, h), flags=cv2.INTER_AREA if scale < .5 else cv2.INTER_LINEAR); mask = cv2.warpPerspective(diff, H, (w, h), flags=cv2.INTER_LINEAR)
    m = cv2.GaussianBlur(mask, (0, 0), .8).astype(np.float32)[..., None] / 255
    return np.clip(photo * (1 - m) + warp * m, 0, 255).astype(np.uint8), H, good, n
