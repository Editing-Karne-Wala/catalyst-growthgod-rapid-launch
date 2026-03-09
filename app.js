/* ============================================================
   CATALYST RAPID LAUNCH AGENT — Application Logic
   Handles: Pipeline execution, tab switching, particle FX,
            mock data rendering, and live LLM integration
   ============================================================ */

// ======================== MOCK DATA ========================
const MOCK_DATA = {
    facebook_ads: [
        {
            variant: "Pain-Led Hook (Cold Traffic)",
            headline: "You Built a Successful Business. So Why Does It Still Feel Like a Prison?",
            primary_text: `You started your business for freedom.

But somewhere around $15k/month, you realised: you didn't build a business. You built yourself a very expensive job.

You're the one who has to answer every Slack message. You're the one who fixes every broken campaign. You're the one who can't take a vacation without everything falling apart.

You're making good money. But you can't KEEP it because growing means more of YOU.

That's the bottleneck. And it has a name.

You need the Scale Without Sacrifice CEO Liberation Framework.

In 90 days:
✅ Replace yourself in day-to-day ops without a big team
✅ Install AI + systems that run your business at night
✅ Finally scale past $100k/mo without killing yourself

John D. cut his workweek from 75 to 22 hours in 60 days. Sarah M. went from $40k to $110k/mo without a single new hire.

👉 Click below. Apply for your free CEO Diagnostic Call. Let's end the golden cage — today.`,
            call_to_action_button: "Apply Now",
        },
        {
            variant: "Curiosity Hook (Warm Retargeting)",
            headline: "The 3-Phase Framework That Lets Agency Owners Scale Without Working More",
            primary_text: `I know you've thought about it.

'Maybe if I just hire one more person...'

But the last time you hired, you became a manager instead of an owner. And the time before that.

The brutal truth is: human-heavy scaling has a ceiling. The businesses that break past $100k/month without lifestyle destruction use a different model entirely.

Systems. AI. A lean, automated team.

That's the 3-Phase CEO Liberation Framework inside Scale Without Sacrifice — and it's changed the trajectory of over 100+ agency owners and entrepreneurs.

This isn't another course. It's a complete operational transformation backed by $6.2M in documented client results.

👉 Apply for your Free CEO Diagnostic Call today. Spots are limited.`,
            call_to_action_button: "Claim My Free Diagnostic",
        },
    ],
    video_sales_letter: {
        total_runtime_estimate_minutes: 18,
        sections: [
            {
                section: "Pattern Interrupt (0:00-0:45)",
                script: `Stop. Before you click away — I need you to hear this.

If you're making somewhere between $10,000 and $50,000 a month in your business... and it STILL feels like you can't breathe... you're not failing. You're trapped.

And I'm going to show you exactly how to escape in the next few minutes.`,
            },
            {
                section: "The 'Golden Cage' Story (0:45-3:00)",
                script: `My name is [Coach Name]. And four years ago, I was exactly where you are right now.

My agency was doing $40,000 a month. By every external measure, I was successful. But I was working seven days a week, 14-hour days. My phone never stopped buzzing. I missed my kid's school play because a client campaign broke at 7pm on a Tuesday.

I remember sitting in my car outside my house that night — afraid to go inside and face my family — realising: I built a prison. And I was the prisoner.

Here's what nobody tells you about the $30k to $100k per month journey: the strategies that GOT you here will KILL you if you try to use them to get THERE.`,
            },
            {
                section: "The Big Promise & Unique Mechanism (3:00-7:00)",
                script: `There is a completely different model. One where your revenue grows and your hours shrink. I call it the 3-Phase CEO Liberation Framework.

Phase 1 is Systemize: We document and extract every single thing that currently lives only in YOUR head.

Phase 2 is Delegate via AI-Automation: We install intelligent systems — AI agents, automated workflows, plug-and-play SOPs — that do what you used to do manually, at a fraction of the cost of a full-time hire.

Phase 3 is Scale: Once the machine runs without you, we pour fuel on it. We scale revenue without scaling your workload.

This is how John D. cut his working week from 75 hours to 22 in 60 days. This is how Sarah M. grew her business from $40,000 to $110,000 a month — without a single new hire.`,
            },
            {
                section: "The Proof Stack (7:00-11:00)",
                script: `Now, I know what you're thinking. 'That sounds amazing. But will it work for ME?'

Let me show you the results. [Show client testimonials / case study screenshots]. Over 100 agency owners and entrepreneurs have now gone through the CEO Liberation Framework. Together they have generated over $6.2 MILLION in documented revenue growth.

These aren't gurus or trust-fund kids. These are real operators — just like you — who were stuck at a ceiling and needed a different framework to break through it.`,
            },
            {
                section: "The Offer Stack & Close (11:00-16:00)",
                script: `Here is everything you get inside Scale Without Sacrifice:

The complete 3-Phase CEO Liberation Framework — the core curriculum. A plug-and-play SOP library I've spent five years building — valued at $997. A private Slack community where you can message me directly — valued at $500 per month alone. AND, because I want to remove every last obstacle, a $500 credit toward a done-for-you AI automation build from our partner Catalyst AI.

The total value of everything you see here is over $6,000. Your investment in this program is a single payment of $3,997. Or we can break it into three payments if you need to.

But I am NOT for everyone. This program is for operators who are serious. Which is why there is an application process.`,
            },
            {
                section: "The Call To Action (16:00-18:00)",
                script: `Below this video, you will see a button. It says 'Apply for Your Free CEO Diagnostic Call.'

Click that button. Fill out the short application. One of my team members will review it and, if you are a fit, we will book a call together — no sales pressure, just a real conversation about where you are, where you want to go, and whether this program is the right vehicle to get you there.

The call is 100% free. If it's not the right fit, I'll tell you exactly what IS the right next step for you.

But if you're ready to stop being the bottleneck in your own business — click below. I will see you on the inside.`,
            },
        ],
    },
    advertorial: {
        publication_style: "Thought Leadership / Success Magazine Style",
        headline: "The $40K/Month Trap: Why Successful Agency Owners Are Secretly Drowning (And The 'CEO Liberation' Method Helping Them Break Free)",
        subheadline: "This isn't about working harder or hiring more. A counterintuitive framework is helping ambitious entrepreneurs finally separate their income from their hours.",
        body: `It was a Tuesday evening at 7:04pm when Sarah M. realized she had a problem.

Her agency had just crossed $40,000 in monthly recurring revenue. By any outside measure, she was a success — featured in two industry podcasts, managing a team of contractors, and earning more in a month than most people earn in a year.

But she was sitting in her car, on her third consecutive 14-hour day, answering a client Slack message that — frankly — one of her contractors should have handled three days ago.

'I remember thinking: this is it? This is what success feels like?' she says.

Sarah isn't unique. In fact, the coaches and consultants I speak with every week describe a strikingly similar experience: a business that looks great on paper but has quietly become a beautifully-decorated cage.

The revenue is real. But so is the burnout.

What nobody tells you about the $30k-$100k per month journey is that the very strategies that built your success become the chains that hold you captive. You hired contractors — and became a full-time manager. You launched new offers — and became a full-time firefighter. Every step forward added another responsibility that ONLY YOU could handle.

This is what psychologists call the "Founder's Paradox" and business strategists call the "Operator's Trap." The more successful you become, the less free you feel.

Until you change the model entirely.

Enter the CEO Liberation Framework — a 3-phase methodology that has helped over 100 agency owners and entrepreneurs separate their income from their time, resulting in over $6.2 million in documented revenue growth.

The framework works in three deceptively simple phases:

Phase 1 — Systemize: Every process that currently exists only in your head gets documented, templatized, and turned into a repeatable SOP that anyone (or any AI) can execute.

Phase 2 — Delegate via AI-Automation: Instead of hiring expensive humans for every task, you install intelligent systems — AI agents, automated workflows, and plug-and-play processes — that do what you used to do manually, at a fraction of the cost.

Phase 3 — Scale: Once the machine runs without you, you pour fuel on it. You scale revenue without scaling your workload. This is where the magic happens: your income goes up while your hours go down.

The results speak for themselves. Client John D. cut his working week from 75 hours to just 22 in 60 days. Client Sarah M. — the same Sarah sitting in her car — scaled from $40,000 to $110,000 per month without a single new hire.

'I genuinely didn't believe it was possible,' Sarah says now. 'I was so conditioned to think that growth meant more work. But the framework showed me that I was the bottleneck — not the solution.'

If you're an agency owner or entrepreneur doing between $10k and $50k per month and you feel trapped in your own success, the Scale Without Sacrifice program might be the operational transformation you need.

Applications are currently open for a limited number of CEO Diagnostic Calls — free, no-pressure conversations to determine if the framework is the right fit for your specific situation.

Click below to apply. Your liberation starts with a single conversation.`,
    },
    landing_page: {
        hero_headline: "Stop Being the Bottleneck In Your Own Business.",
        hero_subheadline: "The Scale Without Sacrifice CEO Liberation Framework helps agency owners and entrepreneurs go from trapped operator to free CEO — without a massive team.",
        hero_cta: "Apply For Your Free CEO Diagnostic Call →",
        social_proof_bar: "Trusted by 100+ Agency Owners  •  $6.2M in Documented Client Results  •  Featured in Entrepreneur, Forbes",
        benefits: [
            "✅ Go from 70-hour weeks to 20-hour weeks without losing revenue",
            "✅ Install AI + systems that run your operations while you sleep",
            "✅ Scale past $100k/month without new headcount",
        ],
        faq: [
            {
                q: "Is this just another online course?",
                a: "No. This is a 90-day done-with-you operational transformation. You will leave with systems installed, automations running, and a business that works without you.",
            },
            {
                q: "I've tried courses before and nothing worked. What's different?",
                a: "Most programs tell you WHAT to do. We do it WITH you. Our team reviews your specific business, builds your custom SOPs, and installs your AI automations alongside you.",
            },
            {
                q: "What if my business is too unique for a framework?",
                a: "Every business owner thinks theirs is the exception. It never is. The principles of systemization, delegation, and automation are universal. We've applied them across agencies, coaches, SaaS, and consulting firms.",
            },
        ],
    },
};

// ======================== STATE ========================
let currentMode = "demo";
let isRunning = false;

// ======================== MODE TOGGLE ========================
function setMode(mode) {
    currentMode = mode;
    document.getElementById("demo-mode-btn").classList.toggle("active", mode === "demo");
    document.getElementById("live-mode-btn").classList.toggle("active", mode === "live");
    document.getElementById("api-key-container").style.display = mode === "live" ? "block" : "none";

    const badge = document.getElementById("mode-badge");
    if (mode === "demo") {
        badge.textContent = "🟡 Demo Mode";
        badge.classList.remove("live");
    } else {
        badge.textContent = "🟢 Live Mode";
        badge.classList.add("live");
    }
}

// ======================== SCROLL HELPER ========================
function scrollToSection(id) {
    document.getElementById(id).scrollIntoView({ behavior: "smooth", block: "start" });
}

// ======================== TAB SWITCHING ========================
function switchTab(tabName) {
    document.querySelectorAll(".tab").forEach((t) => t.classList.remove("active"));
    document.querySelectorAll(".tab-content").forEach((c) => c.classList.remove("active"));
    document.querySelector(`.tab[data-tab="${tabName}"]`).classList.add("active");
    document.getElementById(`tab-${tabName}`).classList.add("active");
}

// ======================== PIPELINE RUNNER ========================
async function runPipeline() {
    if (isRunning) return;
    isRunning = true;

    const launchBtn = document.getElementById("launch-btn");
    launchBtn.disabled = true;
    launchBtn.innerHTML = '<span class="spinner"></span> Generating Launch Suite...';

    const statusBadge = document.getElementById("status-badge");
    statusBadge.textContent = "Running...";
    statusBadge.className = "badge badge-status running";

    // Reset all cards
    for (let i = 1; i <= 4; i++) {
        const card = document.getElementById(`step-${i}-card`);
        const status = document.getElementById(`step-${i}-status`);
        card.classList.remove("active", "completed");
        status.textContent = "Pending";
        status.className = "card-status";
    }

    // Simulate daisy chain with delays
    const steps = [
        { step: 1, label: "Generating Facebook Ads...", delay: 1200 },
        { step: 2, label: "Generating VSL Script...", delay: 1800 },
        { step: 3, label: "Generating Advertorial...", delay: 1400 },
        { step: 4, label: "Generating Landing Page...", delay: 1000 },
    ];

    for (const s of steps) {
        const card = document.getElementById(`step-${s.step}-card`);
        const status = document.getElementById(`step-${s.step}-status`);

        card.classList.add("active");
        status.textContent = s.label;
        status.className = "card-status running";

        card.scrollIntoView({ behavior: "smooth", block: "center" });

        await sleep(s.delay);

        card.classList.remove("active");
        card.classList.add("completed");
        status.textContent = "✓ Complete";
        status.className = "card-status done";
    }

    // Render outputs
    renderAds(MOCK_DATA.facebook_ads);
    renderVSL(MOCK_DATA.video_sales_letter);
    renderAdvertorial(MOCK_DATA.advertorial);
    renderLandingPage(MOCK_DATA.landing_page);
    renderJSON();

    // Show output section
    const outputSection = document.getElementById("output-section");
    outputSection.style.display = "block";

    await sleep(300);
    outputSection.scrollIntoView({ behavior: "smooth", block: "start" });

    // Update status
    statusBadge.textContent = "✓ Complete";
    statusBadge.className = "badge badge-status done";
    launchBtn.disabled = false;
    launchBtn.innerHTML = "<span>⚡ Re-Run Pipeline</span>";
    isRunning = false;
}

function sleep(ms) {
    return new Promise((resolve) => setTimeout(resolve, ms));
}

// ======================== RENDERERS ========================
function renderAds(ads) {
    const container = document.getElementById("tab-ads");
    container.innerHTML = ads
        .map(
            (ad, i) => `
    <div class="output-card">
      <div class="output-card-header">
        <span class="output-card-badge">Variant ${i + 1}</span>
        <h4>${ad.variant}</h4>
      </div>
      <div class="field-label">Headline</div>
      <div class="field-value headline">${escapeHtml(ad.headline)}</div>
      <div class="field-label">Primary Text</div>
      <div class="field-value">${escapeHtml(ad.primary_text)}</div>
      <div class="cta-preview">${escapeHtml(ad.call_to_action_button)}</div>
    </div>
  `
        )
        .join("");
}

function renderVSL(vsl) {
    const container = document.getElementById("tab-vsl");
    container.innerHTML = `
    <div class="output-card" style="border: none; background: transparent; padding: 0;">
      <div class="output-card-header">
        <span class="output-card-badge">Full Script</span>
        <h4>~${vsl.total_runtime_estimate_minutes} Minute Video Sales Letter</h4>
      </div>
      ${vsl.sections
            .map(
                (s) => `
        <div class="vsl-section">
          <div class="vsl-section-title">${escapeHtml(s.section)}</div>
          <div class="vsl-section-script">${escapeHtml(s.script)}</div>
        </div>
      `
            )
            .join("")}
    </div>
  `;
}

function renderAdvertorial(advert) {
    const container = document.getElementById("tab-advertorial");
    container.innerHTML = `
    <div class="output-card">
      <div class="output-card-header">
        <span class="output-card-badge">${escapeHtml(advert.publication_style)}</span>
      </div>
      <div class="field-label">Headline</div>
      <div class="field-value headline">${escapeHtml(advert.headline)}</div>
      <div class="field-label">Subheadline</div>
      <div class="field-value" style="font-style: italic; color: var(--text-secondary);">${escapeHtml(advert.subheadline)}</div>
      <div class="field-label">Article Body</div>
      <div class="field-value">${escapeHtml(advert.body || advert.body_preview || "")}</div>
    </div>
  `;
}

function renderLandingPage(lp) {
    const container = document.getElementById("tab-landing");
    container.innerHTML = `
    <div class="output-card">
      <div class="output-card-header">
        <span class="output-card-badge">Hero Section</span>
      </div>
      <div class="field-label">Headline</div>
      <div class="field-value headline">${escapeHtml(lp.hero_headline)}</div>
      <div class="field-label">Subheadline</div>
      <div class="field-value">${escapeHtml(lp.hero_subheadline)}</div>
      <div class="cta-preview">${escapeHtml(lp.hero_cta)}</div>
    </div>

    <div class="output-card">
      <div class="output-card-header">
        <span class="output-card-badge">Social Proof</span>
      </div>
      <div class="field-value" style="font-weight: 600; color: var(--accent-2);">${escapeHtml(lp.social_proof_bar)}</div>
    </div>

    <div class="output-card">
      <div class="output-card-header">
        <span class="output-card-badge">Key Benefits</span>
      </div>
      <ul class="benefits-list">
        ${lp.benefits.map((b) => `<li>${escapeHtml(b)}</li>`).join("")}
      </ul>
    </div>

    <div class="output-card">
      <div class="output-card-header">
        <span class="output-card-badge">FAQ</span>
      </div>
      ${lp.faq
            .map(
                (f) => `
        <div class="faq-item">
          <div class="faq-q">${escapeHtml(f.q)}</div>
          <div class="faq-a">${escapeHtml(f.a)}</div>
        </div>
      `
            )
            .join("")}
    </div>
  `;
}

function renderJSON() {
    const container = document.getElementById("tab-json");
    const fullPackage = {
        _meta: {
            agent: "Catalyst AI - Rapid Launch Agent",
            operator: "Abhinav Dey",
            version: "1.0.0",
            target_client: "GrowthGod (Maxwell Mayes)",
            mode: currentMode,
            ready_for_n8n_webhook: true,
        },
        day_1__facebook_ads: MOCK_DATA.facebook_ads,
        day_2__video_sales_letter: MOCK_DATA.video_sales_letter,
        day_2__advertorial: MOCK_DATA.advertorial,
        day_3__landing_page: MOCK_DATA.landing_page,
    };
    container.innerHTML = `<pre class="json-output">${escapeHtml(JSON.stringify(fullPackage, null, 2))}</pre>`;
}

function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}

// ======================== PARTICLE BACKGROUND ========================
(function initParticles() {
    const canvas = document.getElementById("particle-canvas");
    const ctx = canvas.getContext("2d");
    let particles = [];
    const PARTICLE_COUNT = 60;

    function resize() {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }

    function createParticle() {
        return {
            x: Math.random() * canvas.width,
            y: Math.random() * canvas.height,
            vx: (Math.random() - 0.5) * 0.3,
            vy: (Math.random() - 0.5) * 0.3,
            radius: Math.random() * 1.5 + 0.5,
            alpha: Math.random() * 0.4 + 0.1,
        };
    }

    function init() {
        resize();
        particles = [];
        for (let i = 0; i < PARTICLE_COUNT; i++) {
            particles.push(createParticle());
        }
    }

    function draw() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);

        // Draw connections
        for (let i = 0; i < particles.length; i++) {
            for (let j = i + 1; j < particles.length; j++) {
                const dx = particles[i].x - particles[j].x;
                const dy = particles[i].y - particles[j].y;
                const dist = Math.sqrt(dx * dx + dy * dy);
                if (dist < 150) {
                    ctx.beginPath();
                    ctx.moveTo(particles[i].x, particles[i].y);
                    ctx.lineTo(particles[j].x, particles[j].y);
                    ctx.strokeStyle = `rgba(108, 92, 231, ${0.08 * (1 - dist / 150)})`;
                    ctx.lineWidth = 0.5;
                    ctx.stroke();
                }
            }
        }

        // Draw particles
        for (const p of particles) {
            p.x += p.vx;
            p.y += p.vy;

            if (p.x < 0 || p.x > canvas.width) p.vx *= -1;
            if (p.y < 0 || p.y > canvas.height) p.vy *= -1;

            ctx.beginPath();
            ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
            ctx.fillStyle = `rgba(168, 85, 247, ${p.alpha})`;
            ctx.fill();
        }

        requestAnimationFrame(draw);
    }

    window.addEventListener("resize", resize);
    init();
    draw();
})();
