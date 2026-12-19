"""Product & Developer pages (6): bizlms, bizready, content-libraries, bizskills, bizai, developers."""
from layout import render_page, proof_rail, closing_cta, logo_bar, g2_badges


def build_product_pages():
    pages = {}

    # 6. BizLMS (products/bizlms.html)
    bizlms_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">BizLMS · Enterprise Learning Management</div>
    <h1>Automated compliance, clear analytics, zero spreadsheet chasing.</h1>
    <p class="sub">Assign role-based learning paths automatically on day one, track renewals across every site, and pull executive-ready audit reports in seconds.</p>
    <div class="cta-row">
      <a class="btn lg" href="../demo.html">Request a Demo</a>
      <a class="quiet" href="content-libraries.html">Explore Content Libraries <span class="arrow">→</span></a>
    </div>
  </div>
</section>

<section class="section product-shot" style="padding-top:8px">
  <div class="wrap">
    <div class="stage-outer shot-frame">
      <div class="stage-window">
        <div class="stage-chrome">
          <div class="chrome-lights"><i></i><i></i><i></i></div>
          <div class="chrome-url">app.bizlibrary.com/dashboard</div>
          <div style="width:44px"></div>
        </div>
        <img src="../assets/brand/product/bizlms-admin-dashboard.png" alt="BizLMS admin dashboard showing assignment status, active learners, approvals, leaderboard, and top topics by launches" width="613" height="408" decoding="async">
      </div>
    </div>
    <p class="shot-caption">The BizLMS admin dashboard: assignment status, approvals, and engagement in one view.</p>
  </div>
</section>

<section class="section" style="padding-top:16px">
  <div class="wrap">
    <div class="steps-grid">
      <div class="step">
        <div class="n">01 · AUTOMATED ASSIGNMENTS</div>
        <h3>Rule-based enrollment</h3>
        <p>Sync roles and departments from your HRIS or SCIM 2.0 provider so new hires and promoted managers automatically get the right tracks.</p>
      </div>
      <div class="step">
        <div class="n">02 · COMPLIANCE GOVERNANCE</div>
        <h3>30-second audit proof</h3>
        <p>Automated due-date reminders, manager escalations, and timestamped completion certificates ready whenever an auditor calls.</p>
      </div>
      <div class="step">
        <div class="n">03 · EXECUTIVE REPORTING</div>
        <h3>Readiness by site &amp; role</h3>
        <p>Compare completion rates, BizSkills gaps, and BizReady roleplay scores in one clean dashboard built for HR and operations leaders.</p>
      </div>
    </div>
  </div>
</section>

{proof_rail(
    [("96%", "Avg required completion"), ("30 sec", "Audit report export"), ("1:1", "Dedicated CXM")],
    "We went from tracking compliance in spreadsheets to having everything automated. I pulled an audit report in 30 seconds.",
    "Michelle M. · Director of Training &amp; Development"
)}

<section class="section canvas">
  <div class="wrap">
    <div class="split">
      <div>
        <div class="eyebrow">Enterprise Identity &amp; Integrations</div>
        <h2>Connects cleanly to your HRIS and SSO.</h2>
        <p>Automate user provisioning, group mapping, and Training History queries via our SCIM API v1.2, or embed BizLibrary courses into another LMS via Content API v1.1.</p>
        <a class="link" href="../developers/index.html">Explore the Developers Portal →</a>
      </div>
      <div class="card">
        <span class="tag">Admin Controls</span>
        <h3>Built for multi-site teams</h3>
        <ul class="check-list">
          <li>Custom branding and audience portals by division or subsidiary</li>
          <li>SCORM 1.2, AICC, xAPI, PDF, and live instructor-led session tracking</li>
          <li>Automated manager digests for upcoming and overdue renewals</li>
          <li>SCIM 2.0 provisioning for Users, Groups, and Training History</li>
        </ul>
      </div>
    </div>
  </div>
</section>

{closing_cta("../", heading="See BizLMS configured for your org chart.", sub="Bring your compliance calendar or onboarding checklist—we'll map it live in 20 minutes.")}
'''
    pages["products/bizlms.html"] = render_page(
        title="BizLMS — Enterprise Learning Management System | BizLibrary",
        description="Automate role-based assignments, compliance tracking, and executive analytics with BizLMS.",
        prefix="../",
        active="platform",
        body_html=bizlms_body,
    )

    # 7. BizReady (products/bizready.html) — WITH WORKING INTERACTIVE 60-SEC ROLEPLAY DEMO
    bizready_body = f'''
<section class="dark-hero">
  <div class="wrap">
    <div class="top">
      <div class="eyebrow on-dark">BizReady · AI Roleplay &amp; Readiness</div>
      <h1>Practice the hard conversations before they cost you.</h1>
      <p class="sub">AI-powered roleplay grounded in your company's actual policies and playbooks—with instant, objective readiness scoring.</p>
      <div class="cta-row">
        <a class="btn lg" href="#roleplay-studio">Try a 60-Second Roleplay</a>
        <a class="quiet white" href="../demo.html">Request a Demo <span class="arrow">→</span></a>
      </div>
    </div>

    <div class="rp-shell" id="roleplay-studio" data-bizready-demo>
      <div class="rp-tabs" role="tablist" aria-label="Roleplay scenarios">
        <button type="button" class="rp-tab on" data-scenario="coaching">Performance Coaching</button>
        <button type="button" class="rp-tab" data-scenario="sales">Enterprise Sales Objection</button>
        <button type="button" class="rp-tab" data-scenario="hr">HR Policy Escalation</button>
        <div class="right"><i></i>Interactive demo · no sign-up</div>
      </div>
      <div class="rp-stage">
        <div class="rp-studio">
          <div class="rp-sh">
            <span class="live"><i></i><span data-rp-timer>LIVE DEMO · 00:42</span></span>
            <span class="sc" data-rp-scenario>Scenario 01 · Giving difficult feedback</span>
          </div>
          <div class="rp-persona">
            <div class="rp-orb"><div class="core" data-rp-initials>MC</div></div>
            <div>
              <div class="nm" data-rp-name>Maya Chen · Senior Account Lead</div>
              <div class="rl">AI persona · interactive practice</div>
            </div>
            <div class="wave" aria-hidden="true">
              <i style="height:6px"></i><i style="height:12px"></i><i style="height:18px"></i><i style="height:10px"></i><i style="height:21px"></i><i style="height:14px"></i><i style="height:18px"></i><i style="height:8px"></i><i style="height:14px"></i><i style="height:6px"></i>
            </div>
          </div>

          <div class="rp-tx" data-rp-tx aria-live="polite"></div>

          <div class="rp-suggestions" data-rp-suggestions aria-label="Suggested replies"></div>

          <div class="rp-input-row">
            <input type="text" data-rp-input placeholder="Type your reply or click a suggestion above..." aria-label="Type your roleplay reply">
            <button type="button" class="rp-send" data-rp-send>Send reply</button>
          </div>
        </div>

        <div class="rp-rub">
          <div class="rh">
            <b>Coaching Rubric</b>
            <span class="pb-pill" data-rp-playbook>✓ Company Playbook v2.4 Active</span>
          </div>
          <div class="scorebox">
            <svg width="84" height="84" viewBox="0 0 96 96" aria-hidden="true">
              <circle cx="48" cy="48" r="40" stroke="#E1EAE6" stroke-width="8" fill="none"/>
              <circle data-rp-ring cx="48" cy="48" r="40" stroke="#00AB3F" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="216 251" transform="rotate(-90 48 48)"/>
              <text data-rp-score x="48" y="56" text-anchor="middle" fill="#1C4A53" font-family="Catamaran" font-weight="800" font-size="28">86</text>
            </svg>
            <div class="cap">
              <b data-rp-score-title>Readiness score · 86/100</b>
              Updated live after each turn, scored against your playbook.
            </div>
          </div>
          <div class="sig-list">
            <div class="t">Real-time evaluation</div>
            <div class="sr"><span>Empathy &amp; Clarity</span><span class="v" data-rp-empathy>94%</span><div class="bar"><i data-rp-empathy-bar style="width:94%"></i></div></div>
            <div class="sr"><span>Ownership &amp; Accountability</span><span class="v" data-rp-ownership>88%</span><div class="bar"><i data-rp-ownership-bar style="width:88%"></i></div></div>
            <div class="sr"><span>Policy Alignment</span><span class="v ok" data-rp-policy>Passed</span></div>
          </div>
          <div class="next-box">
            <div class="t">Recommended next step</div>
            <p data-rp-next>Close the loop: confirm a specific follow-up date and how Maya will hear about account changes first.</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">How BizReady works</div>
      <h2>From watching to doing, in three steps.</h2>
    </div>
    <div class="steps-grid">
      <div class="step"><div class="n">01</div><h3>Attach your playbook</h3><p>Upload your policies, talk tracks, and coaching standards. BizReady scores every conversation against how your company actually works.</p></div>
      <div class="step"><div class="n">02</div><h3>Practice in realistic scenarios</h3><p>Employees rehearse performance reviews, sales objections, and policy escalations with adaptive AI personas, right after the related lesson.</p></div>
      <div class="step"><div class="n">03</div><h3>Verify readiness before launch</h3><p>Objective readiness scores and progress tracking show who is ready—so managers coach with evidence, not guesswork.</p></div>
    </div>
  </div>
</section>

{proof_rail(
    [("75%", "Retention with practice"), ("6x", "More learning gains"), ("60%", "Faster to competency")],
    "It feels like practicing with a real person, incredibly realistic and engaging.",
    "BizReady learner · Sources: Learning Pyramid, Carnegie Mellon Research, Ebbinghaus Forgetting Curve"
)}

{closing_cta("../", heading="Launch a BizReady pilot with your team.", sub="Start with one playbook and one scenario. See readiness scores within your first week.", alt_text="Explore BizReady API roadmap", alt_href="developers/index.html#ecosystem")}
'''
    pages["products/bizready.html"] = render_page(
        title="BizReady — AI Roleplay & Readiness Coaching | BizLibrary",
        description="Practice performance coaching, sales objections, and HR escalations with BizReady AI roleplay grounded in your playbooks.",
        prefix="../",
        active="bizready",
        body_html=bizready_body,
        dark_nav=True,
        sticky_mode="bizready",
    )

    # 8. Content Libraries (products/content-libraries.html)
    content_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">Curated Content Libraries</div>
    <h1>13,000+ micro-learning courses built for real workdays.</h1>
    <p class="sub">Concise 3–7 minute lessons across leadership, compliance, HR, sales, IT &amp; cybersecurity, and workplace safety—kept current and ready in BizLMS or your own LMS via Content API v1.1.</p>
    <div class="cta-row">
      <a class="btn lg" href="../demo.html">Request Catalog Access</a>
      <a class="quiet" href="../developers/index.html">Integrate via Content API <span class="arrow">→</span></a>
    </div>
  </div>
</section>

<section class="section" style="padding-top:16px">
  <div class="wrap">
    <div class="lib-box" data-filter-group>
      <div class="lib-top">
        <div class="pill-tabs">
          <button type="button" class="pill-tab on" data-filter-tab="all">All Categories</button>
          <button type="button" class="pill-tab" data-filter-tab="leadership">Leadership</button>
          <button type="button" class="pill-tab" data-filter-tab="compliance">Compliance</button>
          <button type="button" class="pill-tab" data-filter-tab="hr">HR</button>
          <button type="button" class="pill-tab" data-filter-tab="sales">Sales</button>
          <button type="button" class="pill-tab" data-filter-tab="it">IT &amp; Cybersecurity</button>
          <button type="button" class="pill-tab" data-filter-tab="safety">Workplace Safety</button>
        </div>
        <div class="lib-search">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#8AA0AA" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
          <input type="search" placeholder="Search courses..." aria-label="Search courses" data-filter-search>
        </div>
      </div>

      <div class="lessons-grid three">
        <div class="lesson-card" data-filter-item data-category="leadership">
          <div class="lesson-thumb" style="background:var(--mint)"><span class="cat" style="color:var(--green)">Leadership</span><div class="tt" style="color:var(--teal)">Coaching for Performance</div><div class="play" style="background:var(--teal)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#fff"/></svg></div></div>
          <div class="lesson-meta"><div class="series">SVL_100000 · New Manager Series</div><div class="row"><span class="fmt">Video Lesson</span><span class="pill">5 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="compliance">
          <div class="lesson-thumb" style="background:var(--teal)"><span class="cat" style="color:#7FE0A3">Compliance</span><div class="tt" style="color:#fff">Preventing Workplace Harassment</div><div class="play" style="background:#fff"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#1C4A53"/></svg></div></div>
          <div class="lesson-meta"><div class="series">State-Specific · Annual Compliance</div><div class="row"><span class="fmt">Video + Quiz</span><span class="pill">7 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="hr">
          <div class="lesson-thumb" style="background:var(--mint2)"><span class="cat" style="color:var(--teal)">HR</span><div class="tt" style="color:var(--teal)">Navigating Difficult Conversations</div><div class="play" style="background:var(--teal)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#fff"/></svg></div></div>
          <div class="lesson-meta"><div class="series">People Leadership · Core Track</div><div class="row"><span class="fmt">Video + Roleplay</span><span class="pill">6 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="sales">
          <div class="lesson-thumb" style="background:var(--midnight)"><span class="cat" style="color:#7FE0A3">Sales</span><div class="tt" style="color:#fff">Handling Price Objections</div><div class="play" style="background:var(--sig)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#0B2A1A"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Enterprise Sales Enablement</div><div class="row"><span class="fmt">Video + Practice</span><span class="pill">5 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="it">
          <div class="lesson-thumb" style="background:var(--teal)"><span class="cat" style="color:#7FE0A3">IT &amp; Cybersecurity</span><div class="tt" style="color:#fff">Phishing &amp; Social Engineering Defense</div><div class="play" style="background:#fff"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#1C4A53"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Security Awareness · Required</div><div class="row"><span class="fmt">Interactive Lesson</span><span class="pill">4 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="safety">
          <div class="lesson-thumb" style="background:var(--mint)"><span class="cat" style="color:var(--green)">Workplace Safety</span><div class="tt" style="color:var(--teal)">OSHA Lockout / Tagout Essentials</div><div class="play" style="background:var(--teal)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#fff"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Plant &amp; Field Safety · OSHA</div><div class="row"><span class="fmt">Micro-video + Check</span><span class="pill">6 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="leadership">
          <div class="lesson-thumb" style="background:var(--mint2)"><span class="cat" style="color:var(--teal)">Leadership</span><div class="tt" style="color:var(--teal)">Delegation &amp; Clear Accountability</div><div class="play" style="background:var(--teal)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#fff"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Manager Accelerator · Lesson 3</div><div class="row"><span class="fmt">Video Lesson</span><span class="pill">5 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="compliance">
          <div class="lesson-thumb" style="background:var(--midnight)"><span class="cat" style="color:#7FE0A3">Compliance</span><div class="tt" style="color:#fff">HIPAA &amp; Patient Privacy Basics</div><div class="play" style="background:var(--sig)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#0B2A1A"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Healthcare Compliance Track</div><div class="row"><span class="fmt">Video + Quiz</span><span class="pill">6 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="safety">
          <div class="lesson-thumb" style="background:var(--teal)"><span class="cat" style="color:#7FE0A3">Workplace Safety</span><div class="tt" style="color:#fff">Hazard Communication &amp; SDS</div><div class="play" style="background:#fff"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#1C4A53"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Frontline Safety · OSHA</div><div class="row"><span class="fmt">Micro-video</span><span class="pill">5 min</span></div></div>
        </div>
      </div>

      <div class="lib-foot">
        <span data-filter-count>Showing 9 of 9 featured items</span>
        <span>Multilingual captions · SCORM 1.2 · AICC · xAPI · Content API v1.1</span>
      </div>
    </div>
  </div>
</section>

{closing_cta("../", heading="Preview the exact courses for your workforce.", sub="Tell us your industry and key roles—we'll curate a sample playlist for your team.")}
'''
    pages["products/content-libraries.html"] = render_page(
        title="Content Libraries — 13,000+ Micro-Learning Courses | BizLibrary",
        description="Browse BizLibrary's 13,000+ curated micro-learning courses across Leadership, Compliance, HR, Sales, IT & Cybersecurity, and Workplace Safety.",
        prefix="../",
        active="platform",
        body_html=content_body,
    )

    # 9. BizSkills (products/bizskills.html)
    bizskills_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">BizSkills · Role-Based Skill Intelligence</div>
    <h1>1,500+ workplace skills mapped to 500+ job roles.</h1>
    <p class="sub">Stop guessing which courses belong to which role. BizSkills connects every job family to prioritized skills, curated lessons, and BizReady practice scenarios.</p>
    <div class="cta-row">
      <a class="btn lg" href="../demo.html">Map Your Roles Live</a>
      <a class="quiet" href="../solutions/upskilling.html">See Upskilling Use Case <span class="arrow">→</span></a>
    </div>
  </div>
</section>

<section class="section canvas" data-skills-mapper>
  <div class="wrap">
    <div class="split">
      <div>
        <div class="eyebrow">Interactive Preview</div>
        <h2>Pick a role to see its skill blueprint.</h2>
        <p>BizSkills turns job titles into structured, measurable development tracks—so HR and managers stay aligned on what "ready" means.</p>
        <div class="pill-tabs" style="margin-top:24px">
          <button type="button" class="pill-tab on" data-role-btn="manager">People Manager</button>
          <button type="button" class="pill-tab" data-role-btn="sales">Enterprise AE</button>
          <button type="button" class="pill-tab" data-role-btn="ops">Plant Supervisor</button>
          <button type="button" class="pill-tab" data-role-btn="hr">HR Business Partner</button>
        </div>
      </div>
      <div class="card">
        <span class="tag">Role Blueprint</span>
        <h3 data-role-title>First-Time People Manager</h3>
        <p style="font-size:13.5px;color:var(--muted);margin-top:4px" data-role-meta>18 micro-courses · 2 BizReady roleplays</p>
        <div class="sig-list" data-role-list style="margin-top:16px"></div>
      </div>
    </div>
  </div>
</section>

{proof_rail(
    [("500<em>+</em>", "Job roles mapped"), ("1,500<em>+</em>", "Workplace skills"), ("13,000<em>+</em>", "Aligned courses")],
    "Mapping our supervisors and leads to clear skill tracks gave managers a concrete coaching plan instead of a generic course list.",
    "BizLibrary Enterprise Client · Operations &amp; L&amp;D"
)}

{closing_cta("../", heading="Build a skills matrix your managers actually use.", sub="We'll map 3 of your highest-priority roles during your demo.")}
'''
    pages["products/bizskills.html"] = render_page(
        title="BizSkills — 1,500+ Skills Mapped to 500+ Roles | BizLibrary",
        description="Close workforce skill gaps with BizSkills: 1,500+ workplace skills mapped to 500+ job roles and 13,000+ curated courses.",
        prefix="../",
        active="platform",
        body_html=bizskills_body,
    )

    # 10. BizAI (products/bizai.html)
    bizai_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">BizAI · Practical Workplace AI</div>
    <h1>AI that saves L&amp;D hours and coaches learners—without the hype.</h1>
    <p class="sub">BizAI is embedded where it measurably helps: assembling role-aligned learning paths, surfacing the right micro-lesson in seconds, and powering playbook-grounded BizReady roleplay coaching.</p>
    <div class="cta-row">
      <a class="btn lg" href="../demo.html">See BizAI in Action</a>
      <a class="quiet" href="bizready.html#roleplay-studio">Try BizReady Roleplay <span class="arrow">→</span></a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="card-grid">
      <div class="card">
        <span class="tag">For L&amp;D Admins</span>
        <h3>Smart Path Assembly</h3>
        <p>Turn a job description or business goal into a structured learning track drawn from 13,000+ verified BizLibrary courses—reviewed and approved by your team.</p>
      </div>
      <div class="card">
        <span class="tag">For Learners</span>
        <h3>Contextual Recommendations</h3>
        <p>Surface concise 5-minute lessons aligned to a learner's role, skill gaps, and upcoming milestones instead of forcing them to dig through catalogs.</p>
      </div>
      <div class="card">
        <span class="tag">For Managers</span>
        <h3>Playbook-Grounded Coaching</h3>
        <p>Through BizReady, AI personas adapt in real time while scoring every turn objectively against your own company policies and talk tracks.</p>
      </div>
    </div>
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="split">
      <div>
        <div class="eyebrow">Governance First</div>
        <h2>Your playbooks stay yours.</h2>
        <p>Enterprise buyers don't want black-box AI. BizAI grounds recommendations in BizLibrary's curated catalog and grounds BizReady scoring in the exact policies you approve.</p>
      </div>
      <div class="card">
        <span class="tag">Responsible AI Principles</span>
        <h3>Built for enterprise trust</h3>
        <ul class="check-list">
          <li>Grounded in verified curated content and your uploaded playbooks</li>
          <li>Transparent coaching rubrics with line-by-line feedback</li>
          <li>Human-in-the-loop admin controls before paths publish</li>
          <li>Client policies are never shared across organizations</li>
        </ul>
      </div>
    </div>
  </div>
</section>

{closing_cta("../", heading="See practical AI across your learning workflow.", sub="Walk through BizAI recommendations and BizReady coaching in a live 20-minute session.")}
'''
    pages["products/bizai.html"] = render_page(
        title="BizAI — Practical AI for Learning Paths & Coaching | BizLibrary",
        description="Practical, governed AI across BizLibrary: smart learning path assembly, contextual recommendations, and playbook-grounded BizReady roleplay.",
        prefix="../",
        active="platform",
        body_html=bizai_body,
    )

    # 11. DEVELOPERS / API PORTAL (developers/index.html) — VERIFIED LIVE SPECS + INTERACTIVE EXPLORER
    dev_body = '''
<section class="dev-hero">
  <div class="wrap-wide">
    <div>
      <div class="eyebrow">BizLibrary Developers</div>
      <h1>Build BizLibrary directly into your learning stack.</h1>
      <p class="sub">Integrate 13,000+ courses into any LMS via Content API v1.1 and automate Users, Groups, and Training History with SCIM API v1.2.</p>
      <div class="cta-row left">
        <a class="btn lg" href="../demo.html">Request API Access</a>
        <a class="quiet" href="#api-pillars">Explore API Specs <span class="arrow">→</span></a>
      </div>
      <div class="hchips">
        <span>Content API v1.1</span>
        <span>SCIM API v1.2</span>
        <span>x-api-key</span>
        <span>JSON:API</span>
      </div>
    </div>

    <div class="explorer" data-api-explorer>
      <div class="ex-top">
        <div class="eps" role="tablist" aria-label="API endpoints">
          <button type="button" class="ep-btn on" data-ep="courses"><b class="g">GET</b>/{billing_id}/courses</button>
          <button type="button" class="ep-btn" data-ep="launch"><b class="p">POST</b>/{billing_id}/courses/{code}/launch</button>
          <button type="button" class="ep-btn" data-ep="scim"><b class="p">POST</b>/{billing_id}/scim/v2/Users/.search</button>
        </div>
      </div>
      <div class="ex-body">
        <div class="pane">
          <div class="pane-head">
            <span data-api-req-title>REQUEST · CONTENT API v1.1</span>
            <div class="pane-controls">
              <div class="langs" role="tablist" aria-label="Code language">
                <button type="button" class="lang-btn on" data-lang="curl">cURL</button>
                <button type="button" class="lang-btn" data-lang="csharp">C#</button>
                <button type="button" class="lang-btn" data-lang="node">Node.js</button>
              </div>
              <button type="button" class="copy-btn" data-api-copy>Copy</button>
            </div>
          </div>
          <pre data-api-req-code></pre>
        </div>
        <div class="pane">
          <div class="pane-head">
            <span data-api-res-title>RESPONSE · JSON:API</span>
            <span class="ok">200 OK</span>
          </div>
          <pre data-api-res-code></pre>
        </div>
      </div>
      <div class="ex-foot">
        <span><b>Content API:</b> https://content-api.bizlibrary.com/latest</span>
        <span><b>SCIM 2.0:</b> https://scim-api.bizlibrary.com/prod</span>
      </div>
    </div>
  </div>
</section>

<section class="section" id="api-pillars">
  <div class="wrap">
    <div class="ch-head">
      <div>
        <div class="eyebrow">Two core APIs · Available now</div>
        <h2>Everything you need to connect learning and identity.</h2>
      </div>
      <div>
        <p>Two focused production APIs cover the jobs enterprise engineering teams ask for most: syncing BizLibrary content into your LMS, and keeping users, groups, and training history in sync.</p>
      </div>
    </div>

    <div class="pgrid">
      <div class="pillar">
        <div class="pillar-top">
          <h3>Content API v1.1</h3>
          <span class="badge">Available now</span>
        </div>
        <div class="base-url">Base URL · <b>https://content-api.bizlibrary.com/latest</b></div>
        <div class="base-url">Auth · <b>x-api-key</b> header · Format · <b>JSON:API</b></div>
        <p>Search and filter your licensed catalog, fetch course metadata and poster artwork, generate secure launch sessions, and track learner registrations.</p>
        <ul class="eplist">
          <li><span class="m">GET</span><div><span class="p">/{billing_id}/courses</span><span class="d">Search, filter, facet, and paginate licensed courses</span></div></li>
          <li><span class="m">POST</span><div><span class="p">/{billing_id}/courses/{code}/launch</span><span class="d">Create a secure course launch session for a learner</span></div></li>
          <li><span class="m">GET</span><div><span class="p">/{billing_id}/courses/{code}/launch_link/{standard}</span><span class="d">Retrieve SCORM / xAPI launch links and poster assets</span></div></li>
          <li><span class="m">GET · POST</span><div><span class="p">/{billing_id}/registrations &amp; /export</span><span class="d">Inspect registrations and export catalog packages</span></div></li>
        </ul>
        <div style="margin-top:22px">
          <a class="quiet" href="https://content-api.bizlibrary.com/latest/document/index.html" target="_blank" rel="noopener">Open Content API Swagger docs <span class="arrow">→</span></a>
        </div>
      </div>

      <div class="pillar">
        <div class="pillar-top">
          <h3>SCIM API v1.2</h3>
          <span class="badge">Available now</span>
        </div>
        <div class="base-url">Base URL · <b>https://scim-api.bizlibrary.com/prod</b></div>
        <div class="base-url">Auth · <b>x-api-key</b> header, or <b>Authorization</b> on <b>/oauth/</b> routes</div>
        <p>Manage Users and Groups from your identity provider, and query learner Training History—including in-progress and completed course statuses.</p>
        <ul class="eplist">
          <li><span class="m">GET · POST</span><div><span class="p">/{billing_id}/scim/v2/{resource_type}</span><span class="d">List or create Users and Groups</span></div></li>
          <li><span class="m">POST</span><div><span class="p">/{billing_id}/scim/v2/{resource_type}/.search</span><span class="d">Query Users, Groups, and Training History</span></div></li>
          <li><span class="m">GET · PUT · PATCH</span><div><span class="p">/{billing_id}/scim/v2/{resource_type}/{id}</span><span class="d">Read or update user and group records</span></div></li>
          <li><span class="m">GET</span><div><span class="p">/{billing_id}/scim/v2/ServiceProviderConfig</span><span class="d">Plus ResourceTypes and Schemas discovery</span></div></li>
        </ul>
        <div class="idp-row">
          <span class="lbl">Resources</span>
          <span class="b">Users</span>
          <span class="b">Groups</span>
          <span class="b">Training History</span>
        </div>
        <div style="margin-top:22px">
          <a class="quiet" href="https://scim-api.bizlibrary.com/prod/about/index.html?urls.primaryName=scim-api-dev" target="_blank" rel="noopener">Open SCIM API Swagger docs <span class="arrow">→</span></a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section canvas" id="ecosystem">
  <div class="wrap">
    <div class="ch-head" style="margin-bottom:24px">
      <div>
        <div class="eyebrow">Expanding API ecosystem</div>
        <h2>A platform built to grow.</h2>
      </div>
      <div>
        <p>The same authentication, security, and developer experience will extend to the next set of BizLibrary APIs.</p>
      </div>
    </div>
    <div class="eco-grid">
      <div class="eco-card">
        <div class="top"><h3>BizReady API</h3><span class="badge soon">Coming soon</span></div>
        <p>Trigger AI roleplay scenarios from your own workflows and retrieve objective readiness scores for learners and teams.</p>
        <a class="notify" href="../contact.html#contact-form">Join the early-access list →</a>
      </div>
      <div class="eco-card">
        <div class="top"><h3>Analytics &amp; Reporting APIs</h3><span class="badge soon">Coming soon</span></div>
        <p>Pull completions, progress, and skills data into your BI tools, and keep learning data flowing into the systems your leaders already use.</p>
        <a class="notify" href="../contact.html#contact-form">Join the early-access list →</a>
      </div>
    </div>
  </div>
</section>

<section class="dev-bar">
  <div class="wrap">
    <div class="lbl">Built for developers</div>
    <div class="items">
      <span>REST · JSON</span>
      <span>API Key (x-api-key) &amp; OAuth 2.0</span>
      <span>SCIM 2.0 Standard (RFC 7644)</span>
      <span>OpenAPI / Swagger Docs</span>
    </div>
  </div>
</section>

<section class="close-cta">
  <div class="wrap">
    <h2>Start building in minutes.</h2>
    <p>Request your Billing ID and API Key, then explore every endpoint in the interactive Swagger docs.</p>
    <div class="cta-row">
      <a class="btn lg" href="../demo.html">Request API Access</a>
      <a class="btn lg ghost" href="../contact.html#contact-form">Talk to Solutions Engineering</a>
    </div>
  </div>
</section>
'''
    pages["developers/index.html"] = render_page(
        title="BizLibrary Developers — Content API v1.1 & SCIM API v1.2",
        description="Build BizLibrary into your learning and identity stack with Content API v1.1, SCIM API v1.2, and upcoming BizReady & Reporting APIs.",
        prefix="../",
        active="developers",
        body_html=dev_body,
    )

    return pages
