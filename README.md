# reelOn — Fresher QA Assignment (Sign Up & Rich Profile Testing)

**Candidate Submission by:** Senior QA / SDET Candidate  
**Target Environment:** [https://staging.reelon.in/](https://staging.reelon.in/)  
**Deliverable Workbook:** `reelOn_Fresher_QA_Assignment_Completed.xlsx` / `reelOn_Fresher_QA_Assignment_Test_Case_Template.xlsx`  

---

## 📌 Executive Summary

This repository contains the complete QA test strategy, test execution results, defect reports, UX friction observations, automated Playwright validation scripts, and evidence screenshots for the **reelOn Staging Platform**.

Testing was performed from the perspective of a **first-time creative professional** (actor, filmmaker, creator) discovering the platform, evaluating the entire journey across **Sign Up → Authentication → Profile Onboarding → Rich Profile Exploration → Auditions & Navigation**.

---

## 📊 Test Execution Metrics

| Metric | Count | Details / Methodology |
| :--- | :---: | :--- |
| **Total Test Cases Executed** | **30** | Covering Positive, Negative, Boundary, Validation, Navigation, Persistence, Responsive & UX flows |
| **Passed** | **15** | Mobile boundary masks, whitespace trimming, email format detection, navigation routes, responsive views |
| **Failed** | **4** | Real defects verified with evidence screenshots and linked bug tickets |
| **Blocked** | **11** | Staging SMS gateway / universal mock OTP restrictions documented with environmental rationale |
| **UX Observations Documented** | **5** | Actionable first-time user friction points with concrete recommendations |
| **Genuine Defects Logged** | **3** | Grounded in reproducible runtime defects across desktop and mobile |

### Defects by Severity:
- **Critical (1)**: `BUG-001` — Application gets permanently stuck on splash screen when third-party script (Facebook SDK) fails or is blocked.
- **High (1)**: `BUG-002` — Audition category badges render unreadable white text on white card background.
- **Medium (1)**: `BUG-003` — Facebook social login button renders as an empty white square missing its brand icon.
- **Low (0)**

---

## 📁 Repository Structure

```
├── reelOn_Fresher_QA_Assignment_Completed.xlsx          # Completed official Excel submission workbook
├── reelOn_Fresher_QA_Assignment_Test_Case_Template.xlsx   # Official template populated with all 4 sheets
├── reelOn_Fresher_QA_Assignment.docx                    # Original assignment specification document
├── README.md                                             # Project overview and testing documentation
├── .gitignore                                            # Git ignore rules
│
├── screenshots/                                          # Evidence repository
│   ├── splash_step_60s.png                              # Proof of BUG-001 (stuck splash screen)
│   ├── auth_flow/                                       # Auth screen input validations and states
│   │   ├── 01_auth_screen_ready.png                     # Proof of BUG-003 & UX-001
│   │   ├── TC02_short_mobile_12345_typed.png            # Short mobile test & UX-002 proof
│   │   └── TC08_valid_indian_mobile_typed.png           # Valid Indian phone number test
│   ├── full_site_test/                                  # Desktop navigation & Audition explorer
│   │   └── 04_auditions_page.png                        # Proof of BUG-002 (white badge contrast)
│   ├── mobile_views/                                    # Responsive viewport screenshots (375x812)
│   └── routes/                                          # Route-by-route exploration screenshots
│
└── *.py                                                  # Automated Playwright test & extraction scripts
```

---

## 🐛 Summary of Genuine Bugs Logged

### `BUG-001` [Critical | High Priority]
* **Title**: Application gets permanently stuck on splash screen when external Facebook SDK fails to load / is blocked.
* **Module**: Bootstrap / Start (`https://staging.reelon.in/start`)
* **Impact**: Under real-world network conditions (e.g. ad-blockers, tracking protection, privacy firewalls), `connect.facebook.net/en_US/sdk.js` is blocked (`ERR_CONNECTION_RESET`). The Flutter Web bootstrap process awaits this script without a timeout/fallback, causing `removeSplashFromWeb()` to never execute and trapping users on the splash orb animation indefinitely.
* **Evidence**: `screenshots/splash_step_60s.png`

### `BUG-002` [High | High Priority]
* **Title**: Audition category badges render unreadable white text on white background in audition cards.
* **Module**: Auditions Explorer (`https://staging.reelon.in/audition_list`)
* **Impact**: Category badges (such as *"Digital Audition"*, *"Movie"*) render pure white (`#FFFFFF`) text directly over the top white card container background, violating WCAG AA contrast guidelines and obscuring critical audition tags.
* **Evidence**: `screenshots/full_site_test/04_auditions_page.png`

### `BUG-003` [Medium | Medium Priority]
* **Title**: Facebook social login button renders as a blank white square missing its brand icon.
* **Module**: Authentication (`https://staging.reelon.in/start`)
* **Impact**: The Facebook social authentication button renders as an empty square outline with no icon or text, degrading the visual polish of the sign-in modal.
* **Evidence**: `screenshots/auth_flow/01_auth_screen_ready.png`

---

## 💡 Top First-Time User Experience (UX) Observations

1. **`UX-001` — Ambiguous Dual Input Field (`+91` alongside Email)**:
   * *Observation*: The input field placeholder states *"Enter mobile number or email"*, but the country code badge `[ 🇮🇳 +91 ˅ ]` is permanently fixed to the left, causing confusion for users signing in via email.
   * *Recommendation*: Provide separate segmented tabs (`Mobile` / `Email`) or dynamically hide the country code badge when non-numeric characters/`@` are typed.
2. **`UX-002` — Silent Incomplete Input Disablement**:
   * *Observation*: Entering 9 digits keeps the *Continue* CTA disabled without inline helper text (`10 digits required`) or counter feedback.
   * *Recommendation*: Add clear helper text or allow tapping the button to trigger a descriptive validation toast.
3. **`UX-003` — Lack of Active Filter Counter & "Reset All"**:
   * *Observation*: On `/audition_list`, users selecting multiple filters cannot view active filter count or reset all filters with one click.
   * *Recommendation*: Implement an *"Active Filters (N)"* badge with individual dismiss `✕` tags and a *"Reset All"* button.

---

## ⚖️ Environmental Limitations
* **Live SMS OTP Delivery in Staging**: Entering a valid mobile number does not deliver an SMS OTP nor is a universal mock OTP (e.g. `123456`) enabled on the staging endpoint. Tests requiring an authenticated session (Profile Creation, Cropper.js avatar upload, Rich Profile experience/credits saving, and Logout/Login recovery) were marked as **Blocked** with detailed explanations in strict compliance with the no-fabrication rule.
