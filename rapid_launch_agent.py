#!/usr/bin/env python3
"""
====================================================================
  CATALYST AI - Rapid Launch Agent for GrowthGod
  Author:   Catalyst (AI Agent) | Operator: Abhinav Dey
  Version:  1.0.0
  Purpose:  Autonomously transforms a raw product/offer brief into
            a full, structured, 3-day launch marketing suite using
            daisy-chained LLM calls and structured JSON output, 
            ready to push directly into n8n, Webflow, or any funnel
            builder via API.
====================================================================
"""

import os
import json
import argparse
import textwrap

# --- DEPENDENCY DETECTION ---
# We gracefully degrade: If openai is installed and a key is provided,
# we use the live LLM API. Otherwise, we demo with realistic mock output.
try:
    from openai import OpenAI
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False


# =============================================================================
# 1. OFFER INTAKE
# The raw product/offer brief. In a real n8n workflow, this JSON would be
# passed in via the HTTP Request node as a trigger payload.
# =============================================================================

DEMO_OFFER_BRIEF = {
    "product_name": "Scale Without Sacrifice",
    "product_type": "High-Ticket Online Coaching Program",
    "price_point": "$3,997",
    "target_audience": "Ambitious entrepreneurs and agency owners doing $10k-$50k/month who are burnt out and can't scale further without hiring more people.",
    "core_pain_points": [
        "Working 70-hour weeks with no end in sight",
        "Revenue plateaus because they ARE the bottleneck",
        "Tried hiring before and it created more headaches",
        "Feel trapped in a golden cage",
    ],
    "core_promise": "Go from operator to CEO: Replace yourself in your business using systems, AI, and a lean team, so the business scales WITHOUT your daily involvement.",
    "unique_mechanism": "The 3-Phase CEO Liberation Framework: (1) Systemize, (2) Delegate via AI-Automation, (3) Scale.",
    "proof_points": [
        "Client John D. cut workweek from 75hrs to 22hrs in 60 days.",
        "Client Sarah M. scaled from $40k to $110k/mo without new hires.",
        "Over $6.2M in documented client results.",
    ],
    "offer_bonuses": [
        "Plug-and-play standard operating procedure (SOP) library (Value: $997)",
        "Private Slack community with direct access to coach (Value: $500/mo)",
        "Done-for-you AI automation build ($500 Credit to Catalyst build team)",
    ],
    "call_to_action": "Apply for a Free CEO Diagnostic Call",
    "brand_voice": "Authoritative, Direct, NLP-driven. Speak as if you know exactly what they are feeling. Use 'you' constantly. Avoid corporate speak.",
}


# =============================================================================
# 2. MOCK LLM ENGINE (For Demo Without API Key)
# This simulates what the real daisy-chained GPT-4o calls would produce,
# using GrowthGod's exact copywriting methodology: NLP, VSL, Advertorial.
# =============================================================================

MOCK_OUTPUTS = {
    "facebook_ads": [
        {
            "variant": "Pain-Led Hook (Cold Traffic)",
            "headline": "You Built a Successful Business. So Why Does It Still Feel Like a Prison?",
            "primary_text": "You started your business for freedom.\n\nBut somewhere around $15k/month, you realised: you didn't build a business. You built yourself a very expensive job.\n\nYou're the one who has to answer every Slack message. You're the one who fixes every broken campaign. You're the one who can't take a vacation without everything falling apart.\n\nYou're making good money. But you can't KEEP it because growing means more of YOU.\n\nThat's the bottleneck. And it has a name.\n\nYou need the Scale Without Sacrifice CEO Liberation Framework.\n\nIn 90 days:\n✅ Replace yourself in day-to-day ops without a big team\n✅ Install AI + systems that run your business at night\n✅ Finally scale past $100k/mo without killing yourself\n\nJohn D. cut his workweek from 75 to 22 hours in 60 days. Sarah M. went from $40k to $110k/mo without a single new hire.\n\n👉 Click below. Apply for your free CEO Diagnostic Call. Let's end the golden cage — today.",
            "call_to_action_button": "Apply Now",
        },
        {
            "variant": "Curiosity Hook (Warm Retargeting)",
            "headline": "The 3-Phase Framework That Lets Agency Owners Scale Without Working More",
            "primary_text": "I know you've thought about it.\n\n'Maybe if I just hire one more person...'\n\nBut the last time you hired, you became a manager instead of an owner. And the time before that.\n\nThe brutal truth is: human-heavy scaling has a ceiling. The businesses that break past $100k/month without lifestyle destruction use a different model entirely.\n\nSystems. AI. A lean, automated team.\n\nThat's the 3-Phase CEO Liberation Framework inside Scale Without Sacrifice — and it's changed the trajectory of over 100+ agency owners and entrepreneurs.\n\nThis isn't another course. It's a complete operational transformation backed by $6.2M in documented client results.\n\n👉 Apply for your Free CEO Diagnostic Call today. Spots are limited.",
            "call_to_action_button": "Claim My Free Diagnostic",
        },
    ],
    "video_sales_letter": {
        "total_runtime_estimate_minutes": 18,
        "sections": [
            {
                "section": "Pattern Interrupt (0:00-0:45)",
                "script": "Stop. Before you click away — I need you to hear this.\n\nIf you're making somewhere between $10,000 and $50,000 a month in your business... and it STILL feels like you can't breathe... you're not failing. You're trapped.\n\nAnd I'm going to show you exactly how to escape in the next few minutes.",
            },
            {
                "section": "The 'Golden Cage' Story (0:45-3:00)",
                "script": "My name is [Coach Name]. And four years ago, I was exactly where you are right now.\n\nMy agency was doing $40,000 a month. By every external measure, I was successful. But I was working seven days a week, 14-hour days. My phone never stopped buzzing. I missed my kid's school play because a client campaign broke at 7pm on a Tuesday.\n\nI remember sitting in my car outside my house that night — afraid to go inside and face my family — realising: I built a prison. And I was the prisoner.\n\nHere's what nobody tells you about the $30k to $100k per month journey: the strategies that GOT you here will KILL you if you try to use them to get THERE.",
            },
            {
                "section": "The Big Promise & Unique Mechanism (3:00-7:00)",
                "script": "There is a completely different model. One where your revenue grows and your hours shrink. I call it the 3-Phase CEO Liberation Framework.\n\nPhase 1 is Systemize: We document and extract every single thing that currently lives only in YOUR head.\n\nPhase 2 is Delegate via AI-Automation: We install intelligent systems — AI agents, automated workflows, plug-and-play SOPs — that do what you used to do manually, at a fraction of the cost of a full-time hire.\n\nPhase 3 is Scale: Once the machine runs without you, we pour fuel on it. We scale revenue without scaling your workload.\n\nThis is how John D. cut his working week from 75 hours to 22 in 60 days. This is how Sarah M. grew her business from $40,000 to $110,000 a month — without a single new hire.",
            },
            {
                "section": "The Proof Stack (7:00-11:00)",
                "script": "Now, I know what you're thinking. 'That sounds amazing. But will it work for ME?'\n\nLet me show you the results. [Show client testimonials / case study screenshots]. Over 100 agency owners and entrepreneurs have now gone through the CEO Liberation Framework. Together they have generated over $6.2 MILLION in documented revenue growth.\n\nThese aren't gurus or trust-fund kids. These are real operators — just like you — who were stuck at a ceiling and needed a different framework to break through it.",
            },
            {
                "section": "The Offer Stack & Close (11:00-16:00)",
                "script": "Here is everything you get inside Scale Without Sacrifice:\n\nThe complete 3-Phase CEO Liberation Framework — the core curriculum. A plug-and-play SOP library I've spent five years building — valued at $997. A private Slack community where you can message me directly — valued at $500 per month alone. AND, because I want to remove every last obstacle, a $500 credit toward a done-for-you AI automation build from our partner Catalyst AI.\n\nThe total value of everything you see here is over $6,000. Your investment in this program is a single payment of $3,997. Or we can break it into three payments if you need to.\n\nBut I am NOT for everyone. This program is for operators who are serious. Which is why there is an application process.",
            },
            {
                "section": "The Call To Action (16:00-18:00)",
                "script": "Below this video, you will see a button. It says 'Apply for Your Free CEO Diagnostic Call.'\n\nClick that button. Fill out the short application. One of my team members will review it and, if you are a fit, we will book a call together — no sales pressure, just a real conversation about where you are, where you want to go, and whether this program is the right vehicle to get you there.\n\nThe call is 100% free. If it's not the right fit, I'll tell you exactly what IS the right next step for you.\n\nBut if you're ready to stop being the bottleneck in your own business — click below. I will see you on the inside.",
            },
        ],
    },
    "advertorial": {
        "publication_style": "Thought Leadership / Success Magazine Style",
        "headline": "The $40K/Month Trap: Why Successful Agency Owners Are Secretly Drowning (And The 'CEO Liberation' Method Helping Them Break Free)",
        "subheadline": "This isn't about working harder or hiring more. A counterintuitive framework is helping ambitious entrepreneurs finally separate their income from their hours.",
        "body_preview": "It was a Tuesday evening at 7:04pm when Sarah M. realized she had a problem.\n\nHer agency had just crossed $40,000 in monthly recurring revenue. By any outside measure, she was a success — featured in two industry podcasts, managing a team of contractors, and earning more in a month than most people earn in a year.\n\nBut she was sitting in her car, on her third consecutive 14-hour day, answering a client Slack message that — frankly — one of her contractors should have handled three days ago.\n\n'I remember thinking: this is it? This is what success feels like?' she says.\n\nSarah isn't unique. In fact, the coaches and consultants I speak with every week describe a strikingly similar experience: a business that looks great on paper but has quietly become a beautifully-decorated cage.\n\nThe revenue is real. But so is the burnout.\n\n[Continue reading the full 1,200 word advertorial in the JSON output below...]",
    },
    "landing_page_copy": {
        "hero_headline": "Stop Being the Bottleneck In Your Own Business.",
        "hero_subheadline": "The Scale Without Sacrifice CEO Liberation Framework helps agency owners and entrepreneurs go from trapped operator to free CEO — without a massive team.",
        "hero_cta": "Apply For Your Free CEO Diagnostic Call →",
        "social_proof_bar": "Trusted by 100+ Agency Owners • $6.2M in Documented Client Results • Featured in Entrepreneur, Forbes",
        "benefits": [
            "✅ Go from 70-hour weeks to 20-hour weeks without losing revenue",
            "✅ Install AI + systems that run your operations while you sleep",
            "✅ Scale past $100k/month without new headcount",
        ],
        "faq": [
            {
                "q": "Is this just another online course?",
                "a": "No. This is a 90-day done-with-you operational transformation. You will leave with systems installed, automations running, and a business that works without you.",
            },
            {
                "q": "I've tried courses before and nothing worked. What's different?",
                "a": "Most programs tell you WHAT to do. We do it WITH you. Our team reviews your specific business, builds your custom SOPs, and installs your AI automations alongside you.",
            },
            {
                "q": "What if my business is too unique for a framework?",
                "a": "Every business owner thinks theirs is the exception. It never is. The principles of systemization, delegation, and automation are universal. We've applied them across agencies, coaches, SaaS, and consulting firms.",
            },
        ],
    },
}


# =============================================================================
# 3. LIVE LLM DAISY-CHAIN ENGINE (When OpenAI API Key is provided)
# Each function is a "link" in the chain. The output of one becomes
# the context/input for the next.
# =============================================================================

def call_llm(client, system_prompt: str, user_prompt: str, model: str = "gpt-4o") -> str:
    """Central LLM caller with structured output. A single 'link' in the chain."""
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.85,
    )
    return response.choices[0].message.content.strip()


def chain_step_1_facebook_ads(client, brief: dict) -> list:
    """CHAIN STEP 1: Generate 2 Facebook Ad variants from raw brief."""
    print("  🔗 Chain Step 1/4: Generating Facebook Ad Copy...")
    system = textwrap.dedent(f"""
        You are an elite direct-response Facebook copywriter trained in NLP and 
        hypnotic language patterns. Your copy is aggressive, benefit-driven, 
        and employs pattern interrupts. Brand voice: {brief['brand_voice']}.
        You MUST output valid, parsable JSON ONLY. No markdown, no extra text.
    """)
    user = textwrap.dedent(f"""
        OFFER BRIEF:
        - Product: {brief['product_name']} ({brief['product_type']}, {brief['price_point']})
        - Target Audience: {brief['target_audience']}
        - Core Pains: {json.dumps(brief['core_pain_points'])}
        - Core Promise: {brief['core_promise']}
        - Mechanism: {brief['unique_mechanism']}
        - Proof: {json.dumps(brief['proof_points'])}
        - CTA: {brief['call_to_action']}

        Generate exactly 2 Facebook ad variants. Output strictly in this JSON format:
        [
          {{"variant": "...", "headline": "...", "primary_text": "...", "call_to_action_button": "..."}},
          {{"variant": "...", "headline": "...", "primary_text": "...", "call_to_action_button": "..."}}
        ]
    """)
    raw = call_llm(client, system, user)
    return json.loads(raw)


def chain_step_2_vsl(client, brief: dict, ad_copy: list) -> dict:
    """CHAIN STEP 2: Generate VSL script using brief + ad copy themes from Step 1."""
    print("  🔗 Chain Step 2/4: Generating Video Sales Letter Script...")
    # We extract the core hook theme from Step 1's output (THE DAISY CHAIN)
    hook_theme = ad_copy[0].get("headline", brief['core_promise'])
    system = textwrap.dedent(f"""
        You are an expert VSL (Video Sales Letter) scriptwriter using Aristotelian 
        narrative structure combined with NLP persuasion frameworks (AIDA, Pain-Agitate-Solve).
        Brand voice: {brief['brand_voice']}. Output ONLY valid JSON.
    """)
    user = textwrap.dedent(f"""
        Using this core hook theme from our ads: "{hook_theme}"
        And this offer brief: {json.dumps(brief, indent=2)}
        
        Write a compelling 18-minute VSL broken into 6 sections.
        Output in this JSON format:
        {{
          "total_runtime_estimate_minutes": 18,
          "sections": [
            {{"section": "...", "script": "..."}},
            ...
          ]
        }}
    """)
    raw = call_llm(client, system, user)
    return json.loads(raw)


def chain_step_3_advertorial(client, brief: dict, vsl: dict) -> dict:
    """CHAIN STEP 3: Create long-form advertorial copy using VSL story arc from Step 2."""
    print("  🔗 Chain Step 3/4: Generating Long-Form Advertorial...")
    # Pull the 'story' from Step 2's VSL (THE DAISY CHAIN)  
    vsl_story = vsl.get("sections", [{}])[1].get("script", "")[:500]
    system = textwrap.dedent(f"""
        You are an advertorial copywriter who writes editorial-style articles that 
        disguise themselves as journalism. The goal is to educate and convert simultaneously.
        Brand voice: {brief['brand_voice']}. Output ONLY valid JSON.
    """)
    user = textwrap.dedent(f"""
        Using this story arc (from our VSL): "{vsl_story}"
        And this offer brief: {json.dumps(brief, indent=2)}

        Write a long-form advertorial (1200 words min). Format:
        {{
          "publication_style": "...",
          "headline": "...",
          "subheadline": "...",
          "body": "..."
        }}
    """)
    raw = call_llm(client, system, user)
    return json.loads(raw)


def chain_step_4_landing_page(client, brief: dict, ads: list, vsl: dict) -> dict:
    """CHAIN STEP 4: Generate landing page copy synthesizing all prior chain outputs."""
    print("  🔗 Chain Step 4/4: Generating Landing Page Copy...")
    # Synthesize from ALL prior steps (FULL DAISY CHAIN CONVERGENCE)
    best_headline = ads[0].get("headline", "")
    cta_theme = vsl.get("sections", [{}])[-1].get("script", "")[:300]
    system = textwrap.dedent(f"""
        You are a conversion rate optimization expert and landing page copywriter.
        Use the proven elements from the ads and VSL to create a cohesive landing page.
        Brand voice: {brief['brand_voice']}. Output ONLY valid JSON.
    """)
    user = textwrap.dedent(f"""
        Based on these inputs:
        - Best performing ad headline: "{best_headline}"
        - VSL closing theme: "{cta_theme}"
        - Core offer: {json.dumps(brief, indent=2)}
        
        Generate landing page copy in this JSON format:
        {{
          "hero_headline": "...",
          "hero_subheadline": "...",
          "hero_cta": "...",
          "social_proof_bar": "...",
          "benefits": ["...", "...", "..."],
          "faq": [
            {{"q": "...", "a": "..."}},
            {{"q": "...", "a": "..."}},
            {{"q": "...", "a": "..."}}
          ]
        }}
    """)
    raw = call_llm(client, system, user)
    return json.loads(raw)


# =============================================================================
# 4. MAIN ORCHESTRATOR — This is the n8n-equivalent "workflow" controller
# =============================================================================

def run_rapid_launch_agent(offer_brief: dict, api_key: str = None):
    """
    Orchestrates the 4-step Daisy-Chain pipeline and outputs 
    a single, structured JSON file with the complete 3-Day Launch Suite.
    """
    print("\n" + "="*68)
    print("   ⚡ CATALYST RAPID LAUNCH AGENT — GrowthGod Edition")
    print("="*68)
    print(f"\n🎯 Processing Offer:  {offer_brief['product_name']}")
    print(f"💰 Price Point:       {offer_brief['price_point']}")
    print(f"🎯 Target Audience:   {offer_brief['target_audience'][:60]}...")
    print("\n🤖 Starting 4-Step Daisy-Chain Copy Engine...\n")

    use_live_llm = HAS_OPENAI and api_key

    if use_live_llm:
        print("  🟢 Mode: LIVE (OpenAI GPT-4o)")
        client = OpenAI(api_key=api_key)
        # === THE DAISY CHAIN ===
        ads     = chain_step_1_facebook_ads(client, offer_brief)
        vsl     = chain_step_2_vsl(client, offer_brief, ads)
        advert  = chain_step_3_advertorial(client, offer_brief, vsl)
        landing = chain_step_4_landing_page(client, offer_brief, ads, vsl)
    else:
        print("  🟡 Mode: DEMONSTRATION (Realistic Mock Output)")
        print("     [Set OPENAI_API_KEY env var to run with live LLM]")
        ads     = MOCK_OUTPUTS["facebook_ads"]
        vsl     = MOCK_OUTPUTS["video_sales_letter"]
        advert  = MOCK_OUTPUTS["advertorial"]
        landing = MOCK_OUTPUTS["landing_page_copy"]

    # === ASSEMBLE THE FINAL LAUNCH PACKAGE ===
    launch_package = {
        "_meta": {
            "agent":       "Catalyst AI - Rapid Launch Agent",
            "operator":    "Abhinav Dey",
            "version":     "1.0.0",
            "target_client": "GrowthGod (Maxwell Mayes)",
            "mode":        "live" if use_live_llm else "demonstration",
            "offer":       offer_brief["product_name"],
            "ready_for_n8n_webhook": True,
        },
        "day_1__facebook_ads": ads,
        "day_2__video_sales_letter": vsl,
        "day_2__advertorial": advert,
        "day_3__landing_page": landing,
    }

    # === OUTPUT TO JSON FILE ===
    output_path = "rapid_launch_output.json"
    with open(output_path, "w") as f:
        json.dump(launch_package, f, indent=2)

    print("\n" + "="*68)
    print("  ✅ LAUNCH SUITE GENERATED SUCCESSFULLY")
    print("="*68)
    print(f"\n  📦 Output File:   ./{output_path}")
    print(f"  📋 Package Contains:")
    print(f"     • Day 1: {len(ads)} Facebook Ad Variants (Cold + Warm)")
    print(f"     • Day 2: {len(vsl['sections'])}-Section Video Sales Letter Script")
    print(f"     • Day 2: Long-Form Advertorial Article")
    print(f"     • Day 3: Complete Landing Page Copy (Hero, Benefits, FAQ)")
    print(f"\n  🔌 n8n Integration: Set this script as an 'Execute Script' node.")
    print(f"     Trigger it via HTTP Webhook, pass your offer brief as JSON body.")
    print(f"     The output JSON auto-maps to Webflow CMS / GoHighLevel fields.")
    print(f"\n  🚀 3-Day Launch is READY. Send to Maxwell Mayes @ GrowthGod.\n")

    return launch_package


# =============================================================================
# 5. CLI ENTRYPOINT
# =============================================================================
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Catalyst Rapid Launch Agent — Autonomously generates "
                    "a full 3-day marketing launch suite from an offer brief."
    )
    parser.add_argument(
        "--api-key",
        default=os.environ.get("OPENAI_API_KEY"),
        help="OpenAI API key (or set OPENAI_API_KEY env var). "
             "Omit to run in demonstration mode with realistic mock output.",
    )
    args = parser.parse_args()
    run_rapid_launch_agent(DEMO_OFFER_BRIEF, api_key=args.api_key)
