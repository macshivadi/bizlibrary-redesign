"""Use Cases (5), Industries (5), and Proof Hub (1) = 11 pages."""
from layout import render_page, proof_rail, closing_cta, logo_bar, g2_badges


def _solution_template(
    *,
    eyebrow: str,
    h1: str,
    sub: str,
    secondary_label: str,
    secondary_href: str,
    pillars: list,
    metrics: list,
    quote: str,
    cite: str,
    checklist_eyebrow: str,
    checklist_h2: str,
    checklist_p: str,
    checklist_title: str,
    checklist_items: list,
    cta_h2: str,
) -> str:
    p_html = "".join(
        f'<div class="step"><div class="n">0{i+1}</div><h3>{t}</h3><p>{d}</p></div>'
        for i, (t, d) in enumerate(pillars)
    )
    c_html = "".join(f"<li>{item}</li>" for item in checklist_items)
    return f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">{eyebrow}</div>
    <h1>{h1}</h1>
    <p class="sub">{sub}</p>
    <div class="cta-row">
      <a class="btn lg" href="../demo.html">Request a Demo</a>
      <a class="quiet" href="{secondary_href}">{secondary_label} <span class="arrow">→</span></a>
    </div>
  </div>
</section>

<section class="section" style="padding-top:16px">
  <div class="wrap">
    <div class="steps-grid">{p_html}</div>
  </div>
</section>

{proof_rail(metrics, quote, cite)}

<section class="section canvas">
  <div class="wrap">
    <div class="split">
      <div>
        <div class="eyebrow">{checklist_eyebrow}</div>
        <h2>{checklist_h2}</h2>
        <p>{checklist_p}</p>
        <a class="link" href="../products/bizready.html#roleplay-studio">Try the interactive BizReady demo →</a>
      </div>
      <div class="card">
        <span class="tag">Included in BizLibrary</span>
        <h3>{checklist_title}</h3>
        <ul class="check-list">{c_html}</ul>
      </div>
    </div>
  </div>
</section>

{closing_cta("../", heading=cta_h2)}
'''


def build_solution_pages():
    pages = {}

    use_cases = [
        (
            "solutions/compliance.html",
            "Compliance & Risk Reduction — BizLibrary",
            "Automate compliance training, state-specific renewals, and 30-second audit reporting with BizLibrary.",
            dict(
                eyebrow="Use Case · Compliance & Risk Reduction",
                h1="Audit-ready compliance without chasing spreadsheets.",
                sub="Automate annual assignments, track every completion by site and jurisdiction, and pair required lessons with BizReady policy escalation practice.",
                secondary_label="Explore Content Libraries",
                secondary_href="../products/content-libraries.html",
                pillars=[
                    ("Automated renewals", "Set annual or semi-annual recurrence rules once—BizLMS handles reminders, escalations, and completion certificates."),
                    ("Current regulatory content", "Cover workplace harassment, OSHA, HIPAA, cybersecurity, and ethics with micro-lessons refreshed regularly."),
                    ("30-second audit proof", "Export timestamped completion logs by department, state, or role the moment an auditor requests them."),
                ],
                metrics=[("30 sec", "Audit report pull"), ("96%", "Avg required completion"), ("13,000<em>+</em>", "Curated courses")],
                quote="We went from tracking compliance in spreadsheets to having everything automated. I pulled an audit report in 30 seconds.",
                cite="Michelle M. · Director of Training &amp; Development",
                checklist_eyebrow="From Checkbox to Readiness",
                checklist_h2="Go beyond completion rates.",
                checklist_p="Pair required compliance courses with BizReady HR Policy Escalation roleplays so supervisors know exactly what to say and document when an issue arises.",
                checklist_title="Compliance toolkit",
                checklist_items=[
                    "State-specific workplace harassment and ethics tracks",
                    "Automated overdue manager digests &amp; escalation alerts",
                    "SCIM 2.0 user sync so new hires enroll on day one",
                    "BizReady HR Policy Escalation practice scenarios",
                ],
                cta_h2="Automate your compliance calendar this quarter.",
            ),
        ),
        (
            "solutions/onboarding.html",
            "Faster Employee Onboarding — BizLibrary",
            "Ramp new hires faster with structured 30-60-90 day learning paths, micro-learning, and BizReady practice.",
            dict(
                eyebrow="Use Case · Employee Onboarding",
                h1="Turn day one into measurable readiness.",
                sub="Automatically assign role-specific 30-60-90 day onboarding tracks the moment a new hire lands in your HRIS—so managers spend time coaching, not chasing basics.",
                secondary_label="See BizLMS Automation",
                secondary_href="../products/bizlms.html",
                pillars=[
                    ("Day-one SCIM provisioning", "New hires appear automatically via SCIM 2.0 with their compliance, culture, and role tracks ready to launch."),
                    ("Role-mapped ramp paths", "Use BizSkills blueprints across 500+ roles so every hire learns the exact skills their job requires."),
                    ("Safe practice before go-live", "Let new managers and customer-facing hires rehearse real scenarios in BizReady before solo calls."),
                ],
                metrics=[("60%", "Faster to competency"), ("500<em>+</em>", "Job roles mapped"), ("75%", "Retention with practice")],
                quote="Structured onboarding tracks let every new hire see their 30-60-90 day expectations clearly from their first morning.",
                cite="BizLibrary Client · People Operations",
                checklist_eyebrow="Consistent Across Every Site",
                checklist_h2="One onboarding standard across every location.",
                checklist_p="Whether you hire across one headquarters or twenty regional branches, every employee gets the same high-trust welcome and verifiable completion milestones.",
                checklist_title="Onboarding capabilities",
                checklist_items=[
                    "Automated 30-60-90 day role-based tracks",
                    "Custom company welcome videos &amp; handbook sign-off",
                    "Manager progress dashboards with overdue alerts",
                    "BizReady practice for customer &amp; team conversations",
                ],
                cta_h2="Build a repeatable onboarding engine.",
            ),
        ),
        (
            "solutions/leadership.html",
            "Leadership Development — BizLibrary",
            "Build confident first-time managers and senior leaders with micro-learning and BizReady AI roleplay coaching.",
            dict(
                eyebrow="Use Case · Leadership Development",
                h1="Turn promoted individual contributors into confident coaches.",
                sub="Most managers learn leadership the hard way—during a tough review. Pair 5-minute leadership micro-lessons with BizReady AI roleplay so they practice before it counts.",
                secondary_label="Try Performance Coaching Roleplay",
                secondary_href="../products/bizready.html#roleplay-studio",
                pillars=[
                    ("Micro-lessons that stick", "Short 5-minute videos on delegation, feedback, and accountability fit cleanly into a busy manager's week."),
                    ("Rehearse tough conversations", "Managers practice giving difficult feedback and navigating conflict with adaptive BizReady AI personas."),
                    ("Objective readiness scores", "HR and VPs see readiness scores across every leadership cohort instead of relying on attendance sheets."),
                ],
                metrics=[("75%", "Retention with practice"), ("6x", "More learning gains"), ("1,500<em>+</em>", "Mapped skills")],
                quote="It feels like practicing with a real person, incredibly realistic and engaging.",
                cite="BizReady learner · Leadership Cohort",
                checklist_eyebrow="Built for Every Leadership Tier",
                checklist_h2="From emerging leads to directors.",
                checklist_p="Deploy structured cohorts for first-time supervisors, middle managers, and senior leaders—all guided by your Dedicated Client Experience Manager.",
                checklist_title="Leadership curriculum",
                checklist_items=[
                    "Coaching for Performance &amp; Difficult Conversations",
                    "Delegation, Accountability &amp; Change Management",
                    "BizReady AI roleplay scored on your leadership values",
                    "Cohort analytics and manager skill-gap tracking",
                ],
                cta_h2="Launch a leadership cohort your managers value.",
            ),
        ),
        (
            "solutions/sales-enablement.html",
            "Sales Enablement & Coaching — BizLibrary",
            "Ramp sales reps faster and sharpen objection handling with micro-learning and BizReady AI roleplay.",
            dict(
                eyebrow="Use Case · Sales Enablement",
                h1="Sharpen every discovery call before reps get on the phone.",
                sub="Upload your talk tracks and objection playbooks into BizReady so reps rehearse pricing pushback and executive discovery—with instant, objective coaching.",
                secondary_label="Try Sales Objection Roleplay",
                secondary_href="../products/bizready.html#roleplay-studio",
                pillars=[
                    ("Playbook-grounded practice", "Attach your actual value messaging and competitive talk tracks so every roleplay reflects how you sell."),
                    ("Faster new-rep ramp", "New AEs and BDRs run unlimited practice calls on day one instead of burning live pipeline."),
                    ("Evidence-based coaching", "Sales managers review readiness scores and rubric breakdowns to focus 1:1s where they move revenue."),
                ],
                metrics=[("60%", "Faster to competency"), ("75%", "Retention with practice"), ("6x", "More learning gains")],
                quote="Giving reps a safe place to practice tough pricing objections before live buyer calls raised confidence across the entire floor.",
                cite="BizLibrary Pilot Feedback · Revenue Enablement",
                checklist_eyebrow="Always-On Practice",
                checklist_h2="Reinforce every product launch and quarterly play.",
                checklist_p="Roll out a new messaging playbook on Monday and verify rep readiness across every region by Friday.",
                checklist_title="Sales enablement toolkit",
                checklist_items=[
                    "Enterprise discovery, negotiation &amp; objection micro-courses",
                    "Custom BizReady buyer personas grounded in your playbook",
                    "Objective scoring on discovery, empathy &amp; value framing",
                    "Trackable readiness by rep, team, and region",
                ],
                cta_h2="Pilot BizReady with one sales team this month.",
            ),
        ),
        (
            "solutions/upskilling.html",
            "Workforce Upskilling & Reskilling — BizLibrary",
            "Close skill gaps and retain top talent with BizSkills role mapping and 13,000+ curated micro-courses.",
            dict(
                eyebrow="Use Case · Workforce Upskilling",
                h1="Close skill gaps from within your existing team.",
                sub="Map 1,500+ workplace skills across 500+ job roles with BizSkills, then deliver targeted micro-learning paths that build internal mobility and retention.",
                secondary_label="Explore BizSkills",
                secondary_href="../products/bizskills.html",
                pillars=[
                    ("Role-based skill blueprints", "Start with 500+ pre-mapped roles and tailor priorities to your organization's competency model."),
                    ("Targeted micro-learning", "Learners get focused 5-minute lessons matched to their exact skill gaps—no catalog overwhelm."),
                    ("Visible career pathways", "Give employees clear tracks from individual contributor to lead or cross-functional specialist."),
                ],
                metrics=[("1,500<em>+</em>", "Workplace skills"), ("500<em>+</em>", "Roles mapped"), ("13,000<em>+</em>", "Curated courses")],
                quote="Giving employees clear skill pathways transformed training from a compliance chore into a retention driver.",
                cite="BizLibrary Enterprise Client · Talent Development",
                checklist_eyebrow="Internal Mobility",
                checklist_h2="Measure skill growth quarter over quarter.",
                checklist_p="Combine BizSkills assessments, BizAI path recommendations, and BizReady practice to see which teams are ready for what's next.",
                checklist_title="Upskilling architecture",
                checklist_items=[
                    "1,500+ skills mapped across technical, power &amp; leadership domains",
                    "BizAI smart learning path assembly",
                    "Self-directed career tracks alongside assigned training",
                    "Exportable progress via SCIM 2.0 Training History",
                ],
                cta_h2="Map your workforce skills in 20 minutes.",
            ),
        ),
    ]

    for path, title, desc, cfg in use_cases:
        pages[path] = render_page(
            title=title,
            description=desc,
            prefix="../",
            active="solutions",
            body_html=_solution_template(**cfg),
        )

    industries = [
        (
            "industries/manufacturing.html",
            "Manufacturing Training & Safety LMS — BizLibrary",
            "Shift-friendly OSHA safety, compliance, and frontline supervisor readiness built for manufacturing teams.",
            dict(
                eyebrow="Industry · Manufacturing",
                h1="Safer plants, sharper supervisors, zero shift disruption.",
                sub="Deliver 5-minute OSHA safety, equipment, and frontline leadership lessons designed for multi-shift plants—with automated audit logs for every facility.",
                secondary_label="Browse Safety Courses",
                secondary_href="../products/content-libraries.html",
                pillars=[
                    ("Shift-friendly micro-learning", "Concise 3–7 minute lessons fit into shift huddles and kiosk stations without pulling lines offline."),
                    ("OSHA &amp; hazard compliance", "Cover Lockout/Tagout, HazCom, PPE, and forklift safety with automatic annual recertification."),
                    ("Frontline supervisor coaching", "Equip newly promoted plant leads to coach teams and handle floor escalations with BizReady."),
                ],
                metrics=[("30 sec", "Multi-site audit pull"), ("13,000<em>+</em>", "Curated courses"), ("5 min", "Avg micro-lesson")],
                quote="We went from tracking compliance in spreadsheets to having everything automated. I pulled an audit report in 30 seconds.",
                cite="Michelle M. · Director of Training &amp; Development",
                checklist_eyebrow="Multi-Plant Governance",
                checklist_h2="One system across every facility and shift.",
                checklist_p="Track plant-by-plant completion rates, sync hourly and salaried rosters via SCIM 2.0, and support multilingual workforces seamlessly.",
                checklist_title="Manufacturing essentials",
                checklist_items=[
                    "OSHA general industry &amp; workplace safety micro-videos",
                    "Multilingual captions and mobile/kiosk accessibility",
                    "Plant-level manager dashboards and automated reminders",
                    "Frontline supervisor coaching tracks + BizReady practice",
                ],
                cta_h2="See BizLibrary built for multi-site manufacturing.",
            ),
        ),
        (
            "industries/healthcare.html",
            "Healthcare Training & Compliance LMS — BizLibrary",
            "HIPAA compliance, patient experience, and clinical/non-clinical leadership training for healthcare organizations.",
            dict(
                eyebrow="Industry · Healthcare",
                h1="Keep care teams compliant, supported, and ready.",
                sub="Simplify HIPAA, workplace safety, and non-clinical leadership training across clinics and hospitals—with crisp mobile access for busy care staff.",
                secondary_label="Explore Compliance Solutions",
                secondary_href="../solutions/compliance.html",
                pillars=[
                    ("Zero-friction compliance", "Automate HIPAA privacy, bloodborne pathogens, harassment prevention, and annual policy attestations."),
                    ("Patient &amp; family empathy", "Practice de-escalation and compassionate communication in BizReady before high-stress moments."),
                    ("Nurse &amp; clinic manager support", "Build resilient charge nurses and clinic supervisors with concise 5-minute leadership coaching."),
                ],
                metrics=[("96%", "Avg required completion"), ("30 sec", "Accreditation export"), ("1:1", "Dedicated CXM")],
                quote="Having automated renewals and instant audit exports gave our training team hours back every week to focus on staff development.",
                cite="BizLibrary Healthcare Client · L&amp;D Leadership",
                checklist_eyebrow="Built for Distributed Clinics",
                checklist_h2="Consistent standards across every department.",
                checklist_p="Assign distinct tracks for clinical support, billing, front desk, and management automatically via SCIM 2.0.",
                checklist_title="Healthcare toolkit",
                checklist_items=[
                    "HIPAA, patient privacy &amp; healthcare compliance library",
                    "De-escalation &amp; patient experience micro-learning",
                    "Automated renewal tracking for every clinic location",
                    "BizReady coaching for clinic managers and leads",
                ],
                cta_h2="Streamline training across your healthcare network.",
            ),
        ),
        (
            "industries/financial-services.html",
            "Financial Services Training & Compliance — BizLibrary",
            "Regulatory rigor, cybersecurity awareness, and client advisory coaching for banks, credit unions, and financial firms.",
            dict(
                eyebrow="Industry · Financial Services",
                h1="Regulatory rigor paired with sharper client conversations.",
                sub="Automate ethics, privacy, and cybersecurity compliance while giving branch managers and advisors BizReady practice for high-trust client conversations.",
                secondary_label="Try BizReady Roleplay",
                secondary_href="../products/bizready.html#roleplay-studio",
                pillars=[
                    ("Audit-ready governance", "Maintain timestamped completion records across every branch and business unit for examiner reviews."),
                    ("Cybersecurity &amp; fraud defense", "Keep phishing, social engineering, and data protection top of mind with frequent 4-minute refreshers."),
                    ("Advisory &amp; branch coaching", "Use BizReady to rehearse fee objections, relationship reviews, and sensitive escalations."),
                ],
                metrics=[("30 sec", "Examiner audit export"), ("13,000<em>+</em>", "Curated courses"), ("75%", "Retention with practice")],
                quote="Automated branch reporting and concise micro-lessons lifted completion while cutting administrative follow-up dramatically.",
                cite="BizLibrary Financial Services Client · Training Director",
                checklist_eyebrow="Enterprise Security &amp; Integration",
                checklist_h2="Fits your IT and identity standards.",
                checklist_p="Automate branch roster sync with SCIM API v1.2 (API Key or OAuth 2.0) and deliver courses into your existing portal if needed via Content API v1.1.",
                checklist_title="Financial services capabilities",
                checklist_items=[
                    "Ethics, anti-harassment, privacy &amp; cybersecurity tracks",
                    "Branch-by-branch compliance visibility for regional VPs",
                    "SCIM 2.0 provisioning + Training History API search",
                    "BizReady client advisory and leadership coaching",
                ],
                cta_h2="See how financial teams modernize training with BizLibrary.",
            ),
        ),
        (
            "industries/retail.html",
            "Retail & Hospitality Training — BizLibrary",
            "Faster seasonal associate ramp, mobile micro-learning, and store manager coaching for retail and hospitality.",
            dict(
                eyebrow="Industry · Retail &amp; Hospitality",
                h1="Ramp seasonal teams fast and elevate every store manager.",
                sub="High-turnover locations can't afford week-long classrooms. Deliver mobile-friendly 5-minute lessons and BizReady customer-service practice right on the floor.",
                secondary_label="See Onboarding Solutions",
                secondary_href="../solutions/onboarding.html",
                pillars=[
                    ("Mobile-first associate ramp", "Get new associates floor-ready in days with short customer service, safety, and policy micro-videos."),
                    ("Store manager leadership", "Give store and shift managers practical coaching tools and BizReady practice for tough team conversations."),
                    ("Multi-store visibility", "District managers see completion and readiness across every store in one clean view."),
                ],
                metrics=[("60%", "Faster to competency"), ("5 min", "Mobile micro-lessons"), ("500<em>+</em>", "Roles mapped")],
                quote="Short, practical lessons meant store teams actually completed training between rushes instead of letting it pile up.",
                cite="BizLibrary Retail Client · Field Operations",
                checklist_eyebrow="Built for High-Velocity Teams",
                checklist_h2="Keep every store aligned during peak seasons.",
                checklist_p="Automatically enroll seasonal hires via SCIM 2.0 and deprovision cleanly when cohorts wrap—no manual license cleanup.",
                checklist_title="Retail &amp; hospitality essentials",
                checklist_items=[
                    "Customer service, de-escalation &amp; loss-prevention lessons",
                    "Mobile-friendly 3–6 minute micro-videos",
                    "Automated SCIM 2.0 seasonal hire provisioning",
                    "District-level compliance and readiness dashboards",
                ],
                cta_h2="Ramp your next cohort faster with BizLibrary.",
            ),
        ),
        (
            "industries/public-sector.html",
            "Public Sector & Construction Training — BizLibrary",
            "Accessible OSHA safety, public leadership, and verifiable compliance training for agencies and construction teams.",
            dict(
                eyebrow="Industry · Public Sector &amp; Construction",
                h1="Verifiable safety and accessible compliance for every crew.",
                sub="Equip field crews, project supervisors, and public agency staff with concise OSHA safety, ethics, and leadership training—with audit-ready records across every division.",
                secondary_label="Explore Compliance Solutions",
                secondary_href="../solutions/compliance.html",
                pillars=[
                    ("Field &amp; jobsite safety", "Deliver OSHA safety, hazard recognition, and equipment refreshers accessible from any mobile device."),
                    ("Accessible &amp; inclusive design", "Multilingual captions and clean, distraction-free lessons built for diverse agency and field workforces."),
                    ("Transparent public accountability", "Pull clean completion and certification records by department or crew in seconds."),
                ],
                metrics=[("30 sec", "Compliance export"), ("13,000<em>+</em>", "Curated courses"), ("1:1", "Dedicated CXM")],
                quote="Having every safety and ethics completion tracked automatically across departments eliminated weeks of manual audit prep.",
                cite="BizLibrary Public Sector Client · HR &amp; Safety",
                checklist_eyebrow="Built for Field &amp; Office Alike",
                checklist_h2="One platform for agencies, crews, and supervisors.",
                checklist_p="Pair required safety and ethics training with supervisor coaching so field leads handle documentation and team feedback consistently.",
                checklist_title="Public sector &amp; construction toolkit",
                checklist_items=[
                    "OSHA construction &amp; workplace safety micro-learning",
                    "Ethics, workplace conduct &amp; cybersecurity compliance",
                    "Department and jobsite completion tracking",
                    "Dedicated Client Experience Manager for rollout",
                ],
                cta_h2="Modernize safety and compliance across your teams.",
            ),
        ),
    ]

    for path, title, desc, cfg in industries:
        pages[path] = render_page(
            title=title,
            description=desc,
            prefix="../",
            active="solutions",
            body_html=_solution_template(**cfg),
        )

    # 22. CUSTOMER STORIES / PROOF HUB (customers/index.html)
    customers_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">Customer Stories &amp; Outcomes</div>
    <h1>Real teams. Verified readiness.</h1>
    <p class="sub">See how HR, Operations, and L&amp;D leaders across manufacturing, healthcare, financial services, and enterprise tech use BizLibrary to cut audit prep and build stronger managers.</p>
    <div class="trust-strip">
      <b>G2 Leader, Enterprise · Fall 2026</b>
      <span class="dot"></span>
      <span>Dedicated Client Experience Manager for every client</span>
    </div>
  </div>
</section>

{proof_rail(
    [("30 sec", "Audit report pull"), ("13,000<em>+</em>", "Curated courses"), ("500<em>+</em>", "Job roles mapped")],
    "We went from tracking compliance in spreadsheets to having everything automated. I pulled an audit report in 30 seconds.",
    "Michelle M. · Director of Training &amp; Development"
)}

{logo_bar("../", "Featured clients")}

<section class="section">
  <div class="wrap" data-filter-group>
    <div class="lib-top" style="margin-bottom:28px">
      <div class="pill-tabs">
        <button type="button" class="pill-tab on" data-filter-tab="all">All Industries</button>
        <button type="button" class="pill-tab" data-filter-tab="manufacturing">Manufacturing</button>
        <button type="button" class="pill-tab" data-filter-tab="healthcare">Healthcare</button>
        <button type="button" class="pill-tab" data-filter-tab="financial">Financial Services</button>
        <button type="button" class="pill-tab" data-filter-tab="enterprise">Enterprise &amp; Tech</button>
      </div>
      <span style="font-size:13px;color:var(--muted)" data-filter-count>Showing 4 of 4 featured items</span>
    </div>

    <div class="card-grid two">
      <div class="card" data-filter-item data-category="manufacturing">
        <span class="tag">Manufacturing · Compliance &amp; Safety</span>
        <h3>From spreadsheet tracking to 30-second audit reports</h3>
        <p>“We went from tracking compliance in spreadsheets to having everything automated. I pulled an audit report in 30 seconds.” — Michelle M., Director of Training &amp; Development.</p>
        <ul class="check-list">
          <li>Automated multi-site annual compliance and OSHA safety tracks</li>
          <li>Eliminated manual follow-up with scheduled manager reminders</li>
        </ul>
        <a class="card-link" href="../industries/manufacturing.html">See Manufacturing Solution →</a>
      </div>

      <div class="card" data-filter-item data-category="enterprise">
        <span class="tag">Enterprise · BizReady AI Roleplay</span>
        <h3>Realistic manager coaching before high-stakes reviews</h3>
        <p>“It feels like practicing with a real person, incredibly realistic and engaging.” Learners paired short leadership micro-lessons with BizReady scenarios grounded in company policy.</p>
        <ul class="check-list">
          <li>75% retention with active practice (Learning Pyramid benchmark)</li>
          <li>Objective readiness scores across every coaching cohort</li>
        </ul>
        <a class="card-link" href="../products/bizready.html#roleplay-studio">Try the BizReady Demo →</a>
      </div>

      <div class="card" data-filter-item data-category="healthcare">
        <span class="tag">Healthcare · Multi-Clinic Onboarding</span>
        <h3>Unified HIPAA &amp; supervisor tracks across distributed clinics</h3>
        <p>Standardized day-one compliance and patient-communication lessons across regional clinics with zero IT lift and a Dedicated Client Experience Manager guiding rollout.</p>
        <ul class="check-list">
          <li>Automated role-based assignments by clinic department</li>
          <li>Clean executive completion reporting for accreditation</li>
        </ul>
        <a class="card-link" href="../industries/healthcare.html">See Healthcare Solution →</a>
      </div>

      <div class="card" data-filter-item data-category="financial">
        <span class="tag">Financial Services · Open APIs</span>
        <h3>Automated identity sync and embedded micro-learning</h3>
        <p>Connected enterprise identity providers via SCIM API v1.2 for Users, Groups, and Training History while syncing curated courses directly into existing learner workflows via Content API v1.1.</p>
        <ul class="check-list">
          <li>Zero manual roster uploads or CSV exports</li>
          <li>Live OpenAPI / Swagger documentation for engineering teams</li>
        </ul>
        <a class="card-link" href="../developers/index.html">Explore Developers Portal →</a>
      </div>
    </div>
  </div>
</section>

{closing_cta("../", heading="Ready to write your team's outcome story?", sub="Book a 20-minute demo tailored to your industry and goals.")}
'''
    pages["customers/index.html"] = render_page(
        title="Customer Stories & Outcomes — BizLibrary",
        description="Explore verified BizLibrary customer outcomes across compliance automation, BizReady AI roleplay, and enterprise API integrations.",
        prefix="../",
        active="customers",
        body_html=customers_body,
    )

    return pages
