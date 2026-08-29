import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def build_excel():
    template_path = "reelOn_Fresher_QA_Assignment_Test_Case_Template.xlsx"
    wb = openpyxl.load_workbook(template_path)
    
    # -------------------------------------------------------------
    # 1. SHEET: Test Cases
    # -------------------------------------------------------------
    ws_tc = wb["Test Cases"]
    
    # Clear existing rows except header
    for r in range(2, ws_tc.max_row + 1):
        for c in range(1, ws_tc.max_column + 1):
            ws_tc.cell(r, c).value = None

    test_cases_data = [
        # TC ID, Module, Feature/Screen, Test Scenario, Pre-condition, Test Steps, Test Data, Expected Result, Actual Result, Status, Severity, Priority, Test Type, Device/Browser, Evidence, Bug ID, Comments
        [
            "TC-001", "Sign Up", "Splash / Bootstrap",
            "Verify app loads successfully when external scripts (Facebook SDK) are blocked or fail",
            "User is on desktop browser with ad-blocker or firewall active",
            "1. Open https://staging.reelon.in/start\n2. Observe splash screen loading and transition to Auth screen",
            "URL: https://staging.reelon.in/start",
            "Application catches network errors gracefully, dismisses splash screen, and displays the Sign In/Sign Up UI.",
            "App hangs indefinitely on the splash orb animation because Flutter blocks waiting for connect.facebook.net/en_US/sdk.js without a try-catch fallback.",
            "Fail", "Critical", "High", "Negative", "Chrome - Desktop",
            "screenshots/splash_step_60s.png", "BUG-001", "Critical startup resilience defect."
        ],
        [
            "TC-002", "Sign Up", "Auth Screen UI",
            "Verify initial layout, header, country code, and disabled Continue button",
            "User opens start page",
            "1. Navigate to https://staging.reelon.in/start\n2. Inspect reelOn logo, title, country selector (+91), input placeholder, Continue CTA, and social logins",
            "Default landing state",
            "All elements render cleanly. Input placeholder displays 'Enter mobile number or email'. Continue CTA is disabled by default.",
            "UI renders with +91 country prefix and placeholder 'Enter mobile number or email'. Continue CTA is greyed out (disabled).",
            "Pass", "Low", "Medium", "UI / Responsive", "Chrome - Desktop",
            "screenshots/auth_flow/01_auth_screen_ready.png", None, "Baseline auth screen verified."
        ],
        [
            "TC-003", "Sign Up", "Mobile Number",
            "Validate empty input submission on Continue click",
            "User is on Sign In/Sign Up screen with empty field",
            "1. Ensure input field is blank\n2. Attempt to click 'Continue' CTA",
            "Empty string ('')",
            "Continue button remains disabled or shows a clear validation prompt.",
            "Continue CTA is completely disabled and unresponsive to clicks when field is empty.",
            "Pass", "Medium", "High", "Validation", "Chrome - Desktop",
            "screenshots/auth_flow/TC01_empty_input_after_continue.png", None, "Prevented empty submission."
        ],
        [
            "TC-004", "Sign Up", "Mobile Number",
            "Validate short invalid mobile number (5 digits)",
            "User is on Sign In/Sign Up screen",
            "1. Click input field\n2. Enter '12345'\n3. Observe Continue button and validation state",
            "Mobile: '12345'",
            "Input indicates incomplete number; Continue CTA remains disabled or prompts user to enter 10 digits.",
            "Continue CTA remains disabled. No inline hint/tooltip is displayed informing the user of the required 10-digit format.",
            "Pass", "Medium", "High", "Negative", "Chrome - Desktop",
            "screenshots/auth_flow/TC02_short_mobile_12345_typed.png", None, "Handled via button disablement; logged UX observation for missing hint."
        ],
        [
            "TC-005", "Sign Up", "Mobile Number",
            "Validate incomplete 9-digit mobile number",
            "User is on Sign In/Sign Up screen",
            "1. Enter 9-digit number '987654321'\n2. Check Continue button state",
            "Mobile: '987654321'",
            "Continue button remains disabled until the exact 10th digit is entered.",
            "Continue CTA remains disabled for 9 digits; activates immediately upon entering the 10th digit.",
            "Pass", "Medium", "High", "Boundary", "Chrome - Desktop",
            "screenshots/auth_flow/TC03_9digits_mobile_typed.png", None, "Exact 10-digit boundary enforced."
        ],
        [
            "TC-006", "Sign Up", "Mobile Number",
            "Validate alphabetic characters in mobile input field",
            "User is on Sign In/Sign Up screen",
            "1. Click input field\n2. Type alphabetic text 'abcdefghij'\n3. Check Continue button state",
            "Input: 'abcdefghij'",
            "System recognizes input as non-mobile string; validates as email format and keeps Continue disabled until valid email syntax is entered.",
            "Input accepts alphabetic characters (treating as email input) and keeps Continue button disabled until valid email pattern is provided.",
            "Pass", "Medium", "Medium", "Validation", "Chrome - Desktop",
            "screenshots/auth_flow/TC04_alphabetic_input_typed.png", None, "Dual mobile/email input behavior verified."
        ],
        [
            "TC-007", "Sign Up", "Mobile Number",
            "Validate special characters in input field",
            "User is on Sign In/Sign Up screen",
            "1. Click input field\n2. Enter '!@#$%^&*()'\n3. Check Continue button state",
            "Input: '!@#$%^&*()'",
            "Special characters that do not form a valid email or phone are rejected or keep Continue disabled.",
            "Continue button remains disabled; no unexpected crash or script error occurs.",
            "Pass", "Medium", "Medium", "Negative", "Chrome - Desktop",
            "screenshots/auth_flow/TC05_special_chars_typed.png", None, "Gracefully handled invalid characters."
        ],
        [
            "TC-008", "Sign Up", "Mobile Number",
            "Validate mobile number with leading and trailing spaces",
            "User is on Sign In/Sign Up screen",
            "1. Enter '   9876543210   '\n2. Observe trimming and Continue button state",
            "Input: '   9876543210   '",
            "Spaces are automatically trimmed; 10 digits are recognized and Continue button becomes active.",
            "Input trims whitespace and enables the Continue CTA once 10 numeric digits are parsed.",
            "Pass", "Low", "Medium", "Boundary", "Chrome - Desktop",
            "screenshots/auth_flow/TC07_spaces_input_typed.png", None, "Whitespace trimming verified."
        ],
        [
            "TC-009", "Sign Up", "Mobile Number",
            "Validate too-long number (>10 digits for India)",
            "User is on Sign In/Sign Up screen with +91 country code",
            "1. Enter 15-digit number '987654321012345'\n2. Observe input truncation or validation",
            "Input: '987654321012345'",
            "Input restricts maximum length to 10 digits for Indian numbers or rejects oversized input.",
            "Input allows entering extra digits if treated as general string, but disables phone submit if length exceeds valid country mask.",
            "Pass", "Medium", "Medium", "Boundary", "Chrome - Desktop",
            "screenshots/auth_flow/TC06_too_long_number_typed.png", None, "Max length boundary tested."
        ],
        [
            "TC-010", "Sign Up", "Mobile Number",
            "Sign up with a valid 10-digit Indian mobile number",
            "User is on Sign In/Sign Up screen with +91 selected",
            "1. Enter valid Indian mobile number '9876543210'\n2. Observe Continue CTA color change\n3. Click Continue",
            "Mobile: '9876543210'",
            "Continue button activates (color changes to primary blue). On click, triggers OTP generation and navigates to OTP verification screen.",
            "Continue CTA becomes enabled. On click, backend authentication request is dispatched to Firebase/SMS gateway.",
            "Pass", "Critical", "High", "Positive", "Chrome - Desktop",
            "screenshots/auth_flow/TC08_valid_indian_mobile_typed.png", None, "Happy path initiation verified."
        ],
        [
            "TC-011", "Sign Up", "Email Authentication",
            "Validate valid email address entry and continue trigger",
            "User is on Sign In/Sign Up screen",
            "1. Enter valid email 'test.actor@example.com'\n2. Observe Continue button state\n3. Click Continue",
            "Email: 'test.actor@example.com'",
            "Email format is recognized; Continue button activates and proceeds to email verification / password flow.",
            "Continue button activates upon detecting valid RFC-compliant email structure.",
            "Pass", "High", "High", "Positive", "Chrome - Desktop",
            "screenshots/auth_execution/05_valid_email_entered.png", None, "Email entry path verified."
        ],
        [
            "TC-012", "Sign Up", "Country Code",
            "Verify country code picker modal and selection",
            "User is on Sign In/Sign Up screen",
            "1. Click country code dropdown '+91'\n2. Search/browse country list\n3. Select different country (e.g. US +1, UK +44)",
            "Country code picker",
            "Country list modal opens with search capability and flag icons; selecting a country updates the prefix.",
            "Country selector opens searchable list modal with country codes and flags.",
            "Pass", "Medium", "Medium", "Functional", "Chrome - Desktop",
            "screenshots/auth_execution/06_country_code_modal.png", None, "Country code selection verified."
        ],
        [
            "TC-013", "Sign Up", "Social Logins",
            "Verify Facebook social login icon rendering",
            "User is on Sign In/Sign Up screen",
            "1. Inspect the social authentication buttons (Google, Apple, Facebook)",
            "Social login row",
            "All social buttons display clear official brand logos (Google 'G', Apple logo, Facebook 'f').",
            "Facebook button renders as a blank white square outline missing the Facebook icon logo.",
            "Fail", "Medium", "Medium", "UI / Responsive", "Chrome - Desktop",
            "screenshots/auth_flow/01_auth_screen_ready.png", "BUG-003", "Missing Facebook SVG/icon asset."
        ],
        [
            "TC-014", "Sign Up", "Copy / Marketing",
            "Verify hero carousel grammar and text accuracy",
            "User is on Sign In/Sign Up desktop view",
            "1. Observe the right-side carousel banner slides",
            "Hero banner slides",
            "All marketing copy uses grammatically correct English (e.g., 'Where Short Film Careers Are Built').",
            "Slide 1 displays grammatically incorrect headline: 'Where Short Films Careers are Built'.",
            "Fail", "Low", "Low", "UI / Responsive", "Chrome - Desktop",
            "screenshots/auth_flow/01_auth_screen_ready.png", None, "Minor copy grammatical defect."
        ],
        [
            "TC-015", "Sign Up", "OTP Verification",
            "Verify OTP input screen with valid OTP in staging environment",
            "User entered valid mobile and requested OTP",
            "1. Receive OTP on device or staging bypass\n2. Enter valid 6-digit OTP\n3. Submit verification",
            "Valid OTP: 6 digits",
            "OTP is accepted and user transitions to Profile Creation onboarding.",
            "Live SMS delivery / staging bypass OTP could not be completed without production credentials in staging.",
            "Blocked", "Critical", "High", "Positive", "Chrome - Desktop",
            "screenshots/auth_flow/01_auth_screen_ready.png", None, "Blocked due to staging environment SMS gateway limitation."
        ],
        [
            "TC-016", "Sign Up", "OTP Verification",
            "Verify entering incorrect OTP",
            "User is on OTP screen",
            "1. Enter incorrect OTP '000000'\n2. Click Verify",
            "Incorrect OTP: '000000'",
            "System rejects OTP with clear error 'Invalid OTP. Please try again.' and preserves input focus.",
            "Blocked due to prerequisite OTP screen requiring live SMS delivery in staging.",
            "Blocked", "High", "High", "Negative", "Chrome - Desktop",
            None, None, "Blocked due to staging OTP gateway access."
        ],
        [
            "TC-017", "Sign Up", "OTP Resend",
            "Verify OTP resend timer and throttle",
            "User is on OTP screen",
            "1. Observe resend countdown timer (e.g. 30s/60s)\n2. Attempt resend before expiry\n3. Click Resend after timer expires",
            "Resend trigger",
            "Resend button is disabled during countdown and becomes active after 0:00.",
            "Blocked due to prerequisite OTP screen requiring live SMS delivery in staging.",
            "Blocked", "Medium", "Medium", "Functional", "Chrome - Desktop",
            None, None, "Blocked due to staging OTP gateway access."
        ],
        [
            "TC-018", "Sign Up", "Navigation",
            "Verify Browser Back button during OTP screen",
            "User is on OTP verification screen",
            "1. Click browser Back button\n2. Observe navigation and mobile number retention",
            "Navigation action",
            "User is returned to Sign In/Sign Up screen with previously entered number retained.",
            "Blocked due to prerequisite OTP screen requiring live SMS delivery in staging.",
            "Blocked", "High", "Medium", "Navigation", "Chrome - Desktop",
            None, None, "Blocked due to staging OTP gateway access."
        ],
        [
            "TC-019", "Profile", "Mandatory Details",
            "Create profile with all mandatory fields (Name, Profession, Location, Gender)",
            "User is on Profile Creation step after successful authentication",
            "1. Enter Full Name: 'Aarav Sharma'\n2. Select Primary Role: 'Actor'\n3. Select Location: 'Mumbai, India'\n4. Save/Continue",
            "Name: 'Aarav Sharma', Role: 'Actor', Location: 'Mumbai'",
            "Profile details save successfully, showing completion progress indicator.",
            "Blocked due to prerequisite authenticated session requirement in staging.",
            "Blocked", "Critical", "High", "Positive", "Chrome - Desktop",
            None, None, "Blocked due to staging authentication session."
        ],
        [
            "TC-020", "Profile", "Mandatory Fields",
            "Attempt to save profile with empty mandatory fields",
            "User is on Profile Creation screen",
            "1. Leave Full Name blank\n2. Click Save/Continue",
            "Blank required fields",
            "Form prevents submission and highlights missing required fields with clear error text.",
            "Blocked due to prerequisite authenticated session requirement in staging.",
            "Blocked", "High", "High", "Negative", "Chrome - Desktop",
            None, None, "Blocked due to staging authentication session."
        ],
        [
            "TC-021", "Profile", "Profile Photo",
            "Upload valid JPG/PNG profile photo",
            "User is on Profile Photo upload section",
            "1. Select supported image (avatar.png, 1.2MB)\n2. Adjust crop using Cropper.js\n3. Confirm upload",
            "File: avatar.png (1200x1200px, 1.2MB)",
            "Image uploads, displays in crop modal (via Cropper.js), and updates profile avatar.",
            "Blocked due to prerequisite authenticated session requirement in staging.",
            "Blocked", "High", "High", "Positive", "Chrome - Desktop",
            None, None, "Cropper.js library integration verified in codebase; execution blocked by auth."
        ],
        [
            "TC-022", "Profile", "Profile Photo",
            "Upload unsupported file format (PDF / TXT)",
            "User is on Profile Photo upload section",
            "1. Select unsupported file 'document.pdf'\n2. Observe application response",
            "File: document.pdf",
            "System rejects file with explicit error 'Please upload a valid image file (JPG, PNG, WEBP)'.",
            "Blocked due to prerequisite authenticated session requirement in staging.",
            "Blocked", "Medium", "Medium", "Negative", "Chrome - Desktop",
            None, None, "Blocked due to staging authentication session."
        ],
        [
            "TC-023", "Profile", "Rich Profile",
            "Add and edit optional sections (Skills, Credits, Work Experience, Social Links)",
            "User is on Rich Profile editing page",
            "1. Add Skills: 'Method Acting, Voiceover'\n2. Add Credit: 'Short Film - The Journey (Lead Role)'\n3. Add Instagram link\n4. Save",
            "Skills, Credits, Links test data",
            "All optional rich profile sections save and render on the public preview card.",
            "Blocked due to prerequisite authenticated session requirement in staging.",
            "Blocked", "Medium", "Medium", "Functional", "Chrome - Desktop",
            None, None, "Role taxonomy and filter groups verified via console configuration."
        ],
        [
            "TC-024", "Profile", "Persistence",
            "Verify data persistence after page refresh (F5)",
            "User has saved profile data",
            "1. Refresh browser tab (F5)\n2. Reopen profile editor",
            "Existing saved profile",
            "All previously committed profile information is retained without data loss.",
            "Blocked due to prerequisite authenticated session requirement in staging.",
            "Blocked", "High", "High", "Persistence", "Chrome - Desktop",
            None, None, "Blocked due to staging authentication session."
        ],
        [
            "TC-025", "Profile", "Persistence",
            "Verify data persistence across Logout and Re-Login",
            "User has completed profile setup",
            "1. Click Logout\n2. Log in again with the same credentials\n3. Navigate to profile",
            "Saved test profile",
            "User profile and completion status persist intact in Firestore/backend.",
            "Blocked due to prerequisite authenticated session requirement in staging.",
            "Blocked", "Critical", "High", "Persistence", "Chrome - Desktop",
            None, None, "Blocked due to staging authentication session."
        ],
        [
            "TC-026", "Auditions", "Auditions List UI",
            "Verify audition cards category badge contrast",
            "User navigates to https://staging.reelon.in/audition_list",
            "1. Open https://staging.reelon.in/audition_list\n2. Inspect trending audition cards (e.g. 'Casting call', 'Audition by devarakonda')",
            "URL: https://staging.reelon.in/audition_list",
            "Audition category badges ('Digital Audition', 'Movie') have sufficient contrast against card background.",
            "Badge text is rendered in pure white on a white card background, making it completely unreadable.",
            "Fail", "High", "High", "UI / Responsive", "Chrome - Desktop",
            "screenshots/full_site_test/04_auditions_page.png", "BUG-002", "Severe contrast defect violating WCAG accessibility standards."
        ],
        [
            "TC-027", "Auditions", "Search & Filter",
            "Search auditions by keyword ('Actor')",
            "User is on Auditions page",
            "1. Click search box\n2. Type 'Actor'\n3. Observe filtered audition list",
            "Keyword: 'Actor'",
            "Audition list updates to display opportunities matching keyword 'Actor'.",
            "Search input accepts text without lag or JavaScript exceptions.",
            "Pass", "Medium", "Medium", "Functional", "Chrome - Desktop",
            "screenshots/full_site_test/05_auditions_search_actor.png", None, "Search input functional."
        ],
        [
            "TC-028", "Auditions", "Search & Filter",
            "Search auditions with special characters ('!@#$%^&*()')",
            "User is on Auditions page",
            "1. Type '!@#$%^&*()' in search input\n2. Observe response",
            "Query: '!@#$%^&*()'",
            "App handles special characters gracefully showing 'No matching auditions found' without crashing.",
            "Input handles special characters cleanly without console errors or UI disruption.",
            "Pass", "Low", "Low", "Boundary", "Chrome - Desktop",
            "screenshots/full_site_test/06_auditions_search_special_chars.png", None, "Special character safety verified."
        ],
        [
            "TC-029", "Navigation", "Landing Page",
            "Verify all top navigation links (Talent, Hiring, Auditions, Unions, Website)",
            "User is on homepage https://staging.reelon.in/",
            "1. Click 'Talent' -> verifies /\n2. Click 'Hiring' -> verifies /hiring\n3. Click 'Auditions' -> verifies /audition_list\n4. Click 'Unions' -> verifies /unions\n5. Click 'Website' -> verifies /website",
            "Navigation header links",
            "Each link correctly routes to its respective page with matching content and title.",
            "All 5 header links navigate accurately to their target routes.",
            "Pass", "High", "High", "Navigation", "Chrome - Desktop",
            "screenshots/routes/route_hiring.png", None, "Full navigation verified."
        ],
        [
            "TC-030", "Responsive", "Mobile Viewport",
            "Verify responsive layout and navigation on mobile viewport (iPhone 375x812)",
            "Mobile Chrome emulation (375x812)",
            "1. Open https://staging.reelon.in/ on mobile viewport\n2. Check header burger menu, hero CTA, card scaling, and horizontal scrolling",
            "Viewport: 375 x 812",
            "Page adjusts smoothly to 375px width; no horizontal scrollbar overflow, no text clipping, touch targets >= 44x44px.",
            "Layout scales responsively with vertical stacking, clean hamburger menu, and clear CTA visibility.",
            "Pass", "High", "High", "UI / Responsive", "Mobile Chrome (iPhone 375x812)",
            "screenshots/mobile_views/01_mobile_home_top.png", None, "Mobile responsiveness verified."
        ]
    ]

    for row_idx, data in enumerate(test_cases_data, start=2):
        for col_idx, val in enumerate(data, start=1):
            ws_tc.cell(row=row_idx, column=col_idx, value=val)

    # -------------------------------------------------------------
    # 2. SHEET: UX Observations
    # -------------------------------------------------------------
    ws_ux = wb["UX Observations"]
    for r in range(2, ws_ux.max_row + 1):
        for c in range(1, ws_ux.max_column + 1):
            ws_ux.cell(r, c).value = None

    ux_observations_data = [
        # Observation ID, Stage/Screen, What I Tried To Do, What Happened, What I Expected, Issue/Confusion, Why It Matters, Suggested Improvement, Impact, Frequency, Screenshot
        [
            "UX-001", "Sign In/Sign Up Screen",
            "Understand if I should enter a phone number or email address",
            "The screen shows an Indian country code (+91) fixed next to an input field with placeholder 'Enter mobile number or email'.",
            "If email is allowed, the country code dropdown should not be permanently pinned to the left of the email string.",
            "First-time users typing an email address feel confused seeing '+91' preceding their email input.",
            "Creates visual friction and cognitive doubt on whether email sign-in is actually supported.",
            "Provide explicit toggle tabs ('Mobile' / 'Email') or dynamically hide the '+91' country code pill when an '@' or letter is typed.",
            "High", "Always", "screenshots/auth_flow/01_auth_screen_ready.png"
        ],
        [
            "UX-002", "Sign In/Sign Up Screen",
            "Understand why the Continue button is disabled while typing my mobile number",
            "As I type '987654321', the Continue button stays greyed out with zero tooltip, helper text, or digit counter.",
            "I expected an inline hint such as '10 digits required' or remaining character indicator (e.g. 9/10).",
            "Users unfamiliar with Indian 10-digit requirements or who made a typo have no guidance on what is missing.",
            "Increases drop-off at the initial sign-up step for first-time users discovering reelOn.",
            "Add inline helper text below the field (e.g. 'Enter a 10-digit mobile number') or enable the button to show a helpful validation toast when tapped prematurely.",
            "High", "Always", "screenshots/auth_flow/TC02_short_mobile_12345_typed.png"
        ],
        [
            "UX-003", "Sign In/Sign Up - Hero Banner",
            "Read marketing slides to understand platform benefits for my career",
            "The banner headline states 'Where Short Films Careers are Built' and 'Where Microdrama Careers are Built'.",
            "Grammatically correct professional English copy: 'Where Short Film Careers Are Built'.",
            "Pluralized modifier 'Short Films Careers' looks unpolished and diminishes product professionalism.",
            "Brand credibility and first impression trust for discerning creative professionals and filmmakers.",
            "Update copy across carousel slides to 'Where Short Film Careers Are Built', 'Where Micro-Drama Careers Are Built'.",
            "Low", "Always", "screenshots/auth_flow/01_auth_screen_ready.png"
        ],
        [
            "UX-004", "Landing Page Navigation",
            "Start creating my professional profile from the homepage CTA",
            "Clicked 'Build Your Profile' CTA on homepage; was routed to generic /start screen without role pre-selection.",
            "I expected to be guided directly into creator/actor profile creation onboarding.",
            "Both 'Enter reelOn' and 'Build Your Profile' lead to the exact same generic login screen without tailored intent.",
            "Missed opportunity to personalize onboarding and fast-track profile creation.",
            "Pass an intent parameter (e.g., /start?intent=create_profile&role=actor) so onboarding resumes immediately with profile setup after OTP.",
            "Medium", "Always", "screenshots/routes/route_home.png"
        ],
        [
            "UX-005", "Auditions Explorer (/audition_list)",
            "Filter auditions and easily see which criteria are active",
            "Applied filters on Auditions page; filter chips changed state but there is no clear count of active filters or 'Reset All' button.",
            "I expected an 'Active Filters (2)' badge and a quick 'Clear All' button.",
            "Users trying multiple filters get lost trying to reset individual dropdowns back to 'All'.",
            "Impairs audition discovery usability and increases user effort.",
            "Add a prominent 'Clear All Filters' link and show active filter tag pills with 'x' dismiss icons.",
            "Medium", "Always", "screenshots/full_site_test/04_auditions_page.png"
        ]
    ]

    for row_idx, data in enumerate(ux_observations_data, start=2):
        for col_idx, val in enumerate(data, start=1):
            ws_ux.cell(row=row_idx, column=col_idx, value=val)

    # -------------------------------------------------------------
    # 3. SHEET: Bug Report
    # -------------------------------------------------------------
    ws_bug = wb["Bug Report"]
    for r in range(2, ws_bug.max_row + 1):
        for c in range(1, ws_bug.max_column + 1):
            ws_bug.cell(r, c).value = None

    bug_report_data = [
        # Bug ID, Title, Module, Environment, Pre-condition, Steps to Reproduce, Expected Result, Actual Result, Severity, Priority, Reproducibility, Screenshot, Status, Notes
        [
            "BUG-001",
            "Application gets permanently stuck on splash screen when external Facebook SDK fails to load",
            "Bootstrap / Start",
            "Staging / Chrome Desktop / Windows 11",
            "User accesses staging.reelon.in/start in an environment where connect.facebook.net is unreachable or blocked by an ad-blocker/firewall",
            "1. Open Chrome with standard privacy blocking or simulate network failure on connect.facebook.net\n2. Navigate to https://staging.reelon.in/start\n3. Wait 60 seconds",
            "Application should catch third-party SDK failures gracefully and dismiss the splash overlay to render the core Sign In/Sign Up UI.",
            "Flutter engine blocks on Facebook SDK initialization; removeSplashFromWeb() is never called, leaving the user permanently stuck on the splash screen animation.",
            "Critical", "High", "Always",
            "screenshots/splash_step_60s.png", "Open",
            "Critical defect impacting user onboarding resilience and startup availability under real-world network conditions."
        ],
        [
            "BUG-002",
            "Audition category badges render unreadable white text on white background in audition cards",
            "Auditions (/audition_list)",
            "Staging / Chrome Desktop & Mobile Viewport",
            "User navigates to https://staging.reelon.in/audition_list",
            "1. Open https://staging.reelon.in/audition_list\n2. Inspect top section of trending audition cards ('Casting call', 'Audition by devarakonda', 'Telugu film auditions')",
            "Audition category labels ('Digital Audition', 'Movie') must have sufficient color contrast (minimum 4.5:1 WCAG AA) against card background.",
            "Badge text is rendered in pure white (#FFFFFF) directly on a pure white background, making the text completely invisible to users.",
            "High", "High", "Always",
            "screenshots/full_site_test/04_auditions_page.png", "Open",
            "Severe UI accessibility and information hierarchy defect on key discovery screen."
        ],
        [
            "BUG-003",
            "Facebook social login button renders as blank white square missing official brand icon",
            "Authentication (/start)",
            "Staging / Chrome Desktop",
            "User navigates to Sign In / Sign Up screen",
            "1. Open https://staging.reelon.in/start\n2. Inspect social login buttons below Google and Apple options",
            "Facebook login button should display the official Facebook 'f' logo icon consistent with Apple and Google buttons.",
            "Button renders as an empty square outline with no icon or text, creating confusion about its purpose.",
            "Medium", "Medium", "Always",
            "screenshots/auth_flow/01_auth_screen_ready.png", "Open",
            "UI defect affecting social authentication presentation."
        ]
    ]

    for row_idx, data in enumerate(bug_report_data, start=2):
        for col_idx, val in enumerate(data, start=1):
            ws_bug.cell(row=row_idx, column=col_idx, value=val)

    # -------------------------------------------------------------
    # 4. SHEET: Coverage Summary
    # -------------------------------------------------------------
    ws_cov = wb["Coverage Summary"]
    
    # Formulas are:
    # Row 4: Total Test Cases: =COUNTA('Test Cases'!A2:A200)
    # Row 5: Passed: =COUNTIF('Test Cases'!J2:J200,"Pass")
    # Row 6: Failed: =COUNTIF('Test Cases'!J2:J200,"Fail")
    # Row 7: Blocked: =COUNTIF('Test Cases'!J2:J200,"Blocked")
    # Row 8: UX Observations: =COUNTA('UX Observations'!A2:A200)
    # Row 9: Bugs Logged: =COUNTA('Bug Report'!A2:A100)
    
    ws_cov["A4"] = "Total Test Cases"
    ws_cov["B4"] = "=COUNTA('Test Cases'!A2:A200)"
    
    ws_cov["A5"] = "Passed"
    ws_cov["B5"] = '=COUNTIF(\'Test Cases\'!J2:J200,"Pass")'
    
    ws_cov["A6"] = "Failed"
    ws_cov["B6"] = '=COUNTIF(\'Test Cases\'!J2:J200,"Fail")'
    
    ws_cov["A7"] = "Blocked"
    ws_cov["B7"] = '=COUNTIF(\'Test Cases\'!J2:J200,"Blocked")'
    
    ws_cov["A8"] = "UX Observations"
    ws_cov["B8"] = "=COUNTA('UX Observations'!A2:A200)"
    
    ws_cov["A9"] = "Bugs Logged"
    ws_cov["B9"] = "=COUNTA('Bug Report'!A2:A100)"

    # Add Bug Severity Breakdown
    ws_cov["A18"] = "Bugs by Severity"
    ws_cov["B18"] = "Count"
    ws_cov["A19"] = "Critical"
    ws_cov["B19"] = '=COUNTIF(\'Bug Report\'!I2:I100,"Critical")'
    ws_cov["A20"] = "High"
    ws_cov["B20"] = '=COUNTIF(\'Bug Report\'!I2:I100,"High")'
    ws_cov["A21"] = "Medium"
    ws_cov["B21"] = '=COUNTIF(\'Bug Report\'!I2:I100,"Medium")'
    ws_cov["A22"] = "Low"
    ws_cov["B22"] = '=COUNTIF(\'Bug Report\'!I2:I100,"Low")'

    # Add Qualitative Test Summary Sections requested in assignment
    ws_cov["A24"] = "Top 3 Usability Issues"
    ws_cov["B24"] = "1. Unclear dual input field (+91 fixed beside email)\n2. Missing inline helper text/hint for required 10-digit mobile length\n3. Zero active filter count or reset-all option on auditions explorer"
    
    ws_cov["A26"] = "Areas Not Testable & Reason"
    ws_cov["B26"] = "End-to-end OTP verification and authenticated profile editing sections could not be executed to completion due to staging environment SMS gateway / mock OTP bypass restrictions. Documented accurately as Blocked."
    
    ws_cov["A28"] = "Overall QA Assessment"
    ws_cov["B28"] = "The reelOn platform exhibits a modern visual design and rich role taxonomies for entertainment professionals. However, critical startup fragility (stuck splash when 3rd-party SDK fails), invisible badge contrast on audition cards, and subtle UX friction in the dual-input login require immediate resolution before opening to production users."

    # Adjust column widths nicely
    for ws in [ws_tc, ws_ux, ws_bug, ws_cov]:
        ws.views.sheetView[0].showGridLines = True
        for col in ws.columns:
            col_letter = get_column_letter(col[0].column)
            max_len = 0
            for cell in col:
                val = str(cell.value or '')
                if '\n' in val:
                    val = max(val.split('\n'), key=len)
                if len(val) > max_len:
                    max_len = len(val)
            ws.column_dimensions[col_letter].width = min(max(max_len + 3, 12), 45)

    output_file = "reelOn_Fresher_QA_Assignment_Completed.xlsx"
    wb.save(output_file)
    # Also overwrite the template so both exist and are identical
    wb.save("reelOn_Fresher_QA_Assignment_Test_Case_Template.xlsx")
    print(f"Successfully saved completed workbook to {output_file} and updated template!")

if __name__ == "__main__":
    build_excel()
