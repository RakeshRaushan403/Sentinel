import re
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="SENTINEL Investigation Dashboard",
    page_icon="S",
    layout="wide",
    initial_sidebar_state="collapsed",
)


ROOT = Path(__file__).resolve().parent
STITCH_DIR = ROOT / "stitch_exports" / "platform" / "hosted"

PAGE_FILES = {
    "Home": STITCH_DIR / "landing.html",
    "Analyze": STITCH_DIR / "analysis_workspace.html",
    "Architecture": STITCH_DIR / "architecture_research.html",
    "Report": STITCH_DIR / "forensic_report.html",
}

PAGE_HEIGHTS = {
    "Home": 5200,
    "Analyze": 1800,
    "Architecture": 4200,
    "Report": 4000,
    "Developers": 2400,
    "Docs": 2400,
    "Ethics": 2400,
    "Privacy": 2400,
    "Terms": 2400,
    "Contact": 2400,
}

PAGES = {
    "Home",
    "Analyze",
    "Architecture",
    "Report",
    "Developers",
    "Docs",
    "Ethics",
    "Privacy",
    "Terms",
    "Contact",
}

ROUTE_TARGETS = {
    "sentinel": "?page=Home",
    "home": "?page=Home",
    "about": "?page=Home",
    "analyze": "?page=Analyze",
    "analysis": "?page=Analyze",
    "workspace": "?page=Analyze",
    "start investigation": "?page=Analyze",
    "architecture": "?page=Architecture",
    "explore architecture": "?page=Architecture",
    "research": "?page=Architecture",
    "methodology": "?page=Architecture",
    "evidence": "?page=Report",
    "report": "?page=Report",
    "forensic report": "?page=Report",
    "system status": "?page=Report",
    "documentation": "?page=Docs",
    "docs": "?page=Docs",
    "developers": "?page=Developers",
    "api access": "?page=Developers",
    "request api access": "?page=Developers",
    "contact the lab": "?page=Developers",
    "contact lab": "?page=Developers",
    "terminal": "?page=Developers",
    "article metadata": "?page=Analyze#article-metadata",
    "source info": "?page=Analyze#source-info",
    "forensic logs": "?page=Analyze#forensic-logs",
    "chain of custody": "?page=Analyze#chain-of-custody",
    "export": "?page=Analyze#export-panel",
    "zoom_in": "?page=Analyze#chain-of-custody",
    "refresh": "?page=Analyze",
    "arrow_forward": "?page=Developers",
    "flag for review": "?page=Report",
    "dismiss case": "?page=Home",
    "expand graph": "?page=Report",
    "case files": "?page=Report",
    "ethics & bias": "?page=Ethics",
    "ethics & bias policy": "?page=Ethics",
    "privacy policy": "?page=Privacy",
    "terms of lab use": "?page=Terms",
    "terms of service": "?page=Terms",
    "data handling": "?page=Privacy",
    "project readme": "?page=Docs",
    "forensic support": "?page=Developers",
    "threat reporting": "?page=Developers",
}

HERO_VISUAL = """
<div class="relative hidden lg:flex h-[600px] items-center justify-center" id="hero-visual">
<div class="relative w-full max-w-[520px] h-[360px] rounded-xl border border-border-subtle bg-white/55 shadow-[0_34px_90px_rgba(4,4,3,0.06)] overflow-visible">
<div class="absolute left-10 top-10 h-4 w-36 bg-surface-muted"></div>
<div class="absolute inset-0 pointer-events-none">
<div class="absolute left-[24%] top-[24%] h-px w-[190px] rotate-[-29deg] bg-border-subtle/60 origin-left"></div>
<div class="absolute left-[54%] top-[55%] h-px w-[150px] rotate-[52deg] bg-border-subtle/55 origin-left"></div>
<div class="absolute left-[38%] top-[35%] h-2 w-2 rounded-full bg-on-tertiary-container"></div>
</div>
<div class="absolute left-14 right-10 top-28 h-[142px] rounded-lg border border-border-subtle bg-surface-muted shadow-sm"></div>
<div class="absolute left-24 right-16 top-[158px] h-[116px] rounded-lg border border-border-subtle bg-surface-base shadow-md">
<span class="absolute left-8 top-[-18px] font-label-caps text-[10px] text-primary">CROSS-REFERENCE LOGS</span>
</div>
<div class="absolute left-[104px] top-[178px] z-30 w-[335px] rounded-lg border border-border-subtle bg-white p-8 shadow-xl">
<div class="mb-7 flex items-center justify-between">
<span class="font-label-caps text-[10px] text-accent-bronze">VERDICT</span>
<span class="material-symbols-outlined text-error text-lg">gavel</span>
</div>
<div class="mb-3 h-2 w-full rounded bg-surface-muted">
<div class="h-full w-[85%] rounded bg-error"></div>
</div>
<p class="font-label-caps text-[10px] text-primary">98.2% PROBABILITY: FALSE</p>
</div>
</div>
</div>
"""

COMMON_FOOTER = """
<footer class="w-full mt-section-gap border-t border-border-subtle bg-surface-base">
<div class="grid grid-cols-1 md:grid-cols-4 gap-gutter px-margin-desktop py-section-gap max-w-container-max mx-auto">
<div class="col-span-1 md:col-span-1">
<div class="font-headline-xl text-headline-xl text-primary mb-8">SENTINEL</div>
<p class="font-body-md text-on-surface-variant">A research prototype for multimodal fake news detection, claim verification, graph reasoning, and explainable LLaMA-3 adjudication.</p>
</div>
<div>
<h6 class="font-label-caps text-label-caps text-primary mb-6">RESOURCES</h6>
<ul class="space-y-4">
<li><a class="font-label-caps text-label-caps text-on-surface-variant hover:text-accent-bronze transition-colors duration-300 hover:underline decoration-accent-bronze underline-offset-4" href="?page=Ethics" target="_parent">Ethics &amp; Bias</a></li>
<li><a class="font-label-caps text-label-caps text-on-surface-variant hover:text-accent-bronze transition-colors duration-300 hover:underline decoration-accent-bronze underline-offset-4" href="?page=Architecture" target="_parent">Methodology</a></li>
<li><a class="font-label-caps text-label-caps text-on-surface-variant hover:text-accent-bronze transition-colors duration-300 hover:underline decoration-accent-bronze underline-offset-4" href="?page=Developers" target="_parent">API Access</a></li>
</ul>
</div>
<div>
<h6 class="font-label-caps text-label-caps text-primary mb-6">LEGAL</h6>
<ul class="space-y-4">
<li><a class="font-label-caps text-label-caps text-on-surface-variant hover:text-accent-bronze transition-colors duration-300 hover:underline decoration-accent-bronze underline-offset-4" href="?page=Privacy" target="_parent">Privacy Policy</a></li>
<li><a class="font-label-caps text-label-caps text-on-surface-variant hover:text-accent-bronze transition-colors duration-300 hover:underline decoration-accent-bronze underline-offset-4" href="?page=Terms" target="_parent">Terms of Lab Use</a></li>
</ul>
</div>
<div>
<h6 class="font-label-caps text-label-caps text-primary mb-6">CONTACT</h6>
<ul class="space-y-4">
<li><a class="font-label-caps text-label-caps text-on-surface-variant hover:text-accent-bronze transition-colors duration-300 hover:underline decoration-accent-bronze underline-offset-4" href="?page=Contact" target="_parent">Contact Lab</a></li>
<li><a class="font-label-caps text-label-caps text-on-surface-variant hover:text-accent-bronze transition-colors duration-300 hover:underline decoration-accent-bronze underline-offset-4" href="?page=Docs" target="_parent">Project README</a></li>
</ul>
</div>
</div>
<div class="max-w-container-max mx-auto px-margin-desktop py-8 border-t border-border-subtle/50 text-center">
<span class="font-label-caps text-[10px] text-on-surface-variant opacity-60">SENTINEL research prototype. Built with RoBERTa, CLIP, HGT, FAISS, Streamlit, and Ollama.</span>
</div>
</footer>
"""

AUTO_RESIZE_SCRIPT = """
<script id="streamlit-auto-height">
(() => {
  function resizeFrame() {
    const height = Math.ceil(Math.max(
      document.body.scrollHeight,
      document.body.offsetHeight,
      document.documentElement.clientHeight,
      document.documentElement.scrollHeight,
      document.documentElement.offsetHeight
    ));
    if (!window.frameElement) return;
    window.frameElement.style.height = `${height}px`;
    window.frameElement.style.minHeight = `${height}px`;
    const wrapper = window.frameElement.parentElement;
    if (wrapper) {
      wrapper.style.height = `${height}px`;
      wrapper.style.minHeight = `${height}px`;
    }
  }

  window.addEventListener("load", resizeFrame);
  window.addEventListener("resize", resizeFrame);
  new MutationObserver(resizeFrame).observe(document.documentElement, {
    childList: true,
    subtree: true,
    attributes: true
  });
  requestAnimationFrame(resizeFrame);
  setTimeout(resizeFrame, 250);
  setTimeout(resizeFrame, 1000);
})();
</script>
"""


def hide_streamlit_shell():
    st.markdown(
        """
        <style>
        html, body, [data-testid="stAppViewContainer"] {
            margin: 0;
            padding: 0;
            background: #f9f9ff;
        }

        [data-testid="stHeader"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        [data-testid="stSidebar"],
        footer {
            display: none !important;
        }

        .block-container {
            max-width: none !important;
            padding: 0 !important;
            margin: 0 !important;
        }

        iframe {
            display: block;
            width: 100%;
            border: 0;
        }

        .sentinel-host-nav {
            position: fixed;
            inset: 0 0 auto 0;
            height: 80px;
            z-index: 999999;
            background: rgba(253, 249, 241, 0.9);
            backdrop-filter: blur(14px);
            border-bottom: 1px solid #D5C7AF;
        }

        .sentinel-host-nav__inner {
            height: 80px;
            max-width: 1440px;
            margin: 0 auto;
            padding: 0 64px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 32px;
        }

        .sentinel-host-nav__brand {
            color: #040403;
            font-family: Georgia, "Times New Roman", serif;
            font-size: 48px;
            line-height: 1;
            font-weight: 500;
            letter-spacing: 0;
            text-decoration: none;
        }

        .sentinel-host-nav__brand:visited,
        .sentinel-host-nav__brand:hover,
        .sentinel-host-nav__brand:active {
            color: #040403;
            text-decoration: none;
        }

        .sentinel-host-nav__links {
            display: flex;
            align-items: center;
            gap: 32px;
        }

        .sentinel-host-nav__link,
        .sentinel-host-nav__cta {
            font-family: "IBM Plex Sans", Inter, sans-serif;
            font-size: 12px;
            line-height: 1.2;
            letter-spacing: .1em;
            font-weight: 600;
            text-transform: uppercase;
            text-decoration: none;
            white-space: nowrap;
        }

        .sentinel-host-nav__link {
            color: #474740;
            padding-bottom: 4px;
            border-bottom: 1px solid transparent;
        }

        .sentinel-host-nav__link:visited {
            color: #474740;
        }

        .sentinel-host-nav__link:hover,
        .sentinel-host-nav__link.is-active {
            color: #040403;
            border-bottom-color: transparent;
        }

        .sentinel-host-nav__cta {
            color: #ffffff;
            background: #040403;
            padding: 12px 24px;
            border-radius: 4px;
        }

        .sentinel-host-nav__cta:visited,
        .sentinel-host-nav__cta:hover,
        .sentinel-host-nav__cta:active {
            color: #ffffff;
            text-decoration: none;
        }

        .sentinel-host-nav__cta:hover {
            background: #1e1e1a;
        }

        @media (max-width: 900px) {
            .sentinel-host-nav__inner {
                padding: 0 24px;
            }

            .sentinel-host-nav__brand {
                font-size: 34px;
            }

            .sentinel-host-nav__links {
                gap: 16px;
                overflow-x: auto;
            }

            .sentinel-host-nav__cta {
                display: none;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_host_nav(page):
    items = [
        ("Home", "Home"),
        ("Analyze", "Analyze"),
        ("Architecture", "Architecture"),
        ("Evidence", "Report"),
        ("Research", "Architecture"),
        ("Documentation", "Docs"),
        ("Developers", "Developers"),
    ]
    links = []
    for label, target in items:
        target_page = target.split("#", 1)[0]
        href = f"?page={target}"
        active = " is-active" if page == target_page else ""
        links.append(
            f'<a class="sentinel-host-nav__link{active}" href="{href}" target="_self">{label}</a>'
        )

    st.markdown(
        f"""
        <div class="sentinel-host-nav">
            <div class="sentinel-host-nav__inner">
                <a class="sentinel-host-nav__brand" href="?page=Home" target="_self">SENTINEL</a>
                <div class="sentinel-host-nav__links">
                    {''.join(links)}
                </div>
                <a class="sentinel-host-nav__cta" href="?page=Analyze" target="_self">Start Investigation</a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def current_page():
    raw = st.query_params.get("page", "Home")
    if isinstance(raw, list):
        raw = raw[0] if raw else "Home"
    value = str(raw).strip().title()
    return value if value in PAGES else "Home"


def clean_stitch_html(markup):
    # Some Stitch exports wrap the HTML in a markdown fence marker.
    markup = markup.replace("```html", "").replace("```", "")
    markup = markup.replace("<head>", '<head><base target="_parent">', 1)
    compatibility_css = """
    <style id="streamlit-stitch-compat">
        body > header.fixed,
        body > nav.fixed,
        body > header[class*="fixed"],
        body > nav[class*="fixed"] {
            display: none !important;
        }
        main.pt-20,
        div.pt-20,
        .pt-20 {
            padding-top: 0 !important;
        }
        body > main.flex.h-screen {
            height: auto !important;
            min-height: 960px !important;
            overflow: visible !important;
        }
        body > main.flex.h-screen > aside.h-screen {
            height: auto !important;
            min-height: 960px !important;
        }
        body > main.flex.h-screen section.overflow-hidden,
        body > main.flex.h-screen div.overflow-hidden {
            overflow: visible !important;
        }
        body > main.flex.h-screen .flex-1 {
            min-height: 0 !important;
        }
        .animate-on-load,
        .reveal-on-scroll,
        .animate-unfold {
            opacity: 1 !important;
            transform: none !important;
            animation-play-state: running !important;
        }
        body {
            overflow-x: hidden;
        }
        [id] {
            scroll-margin-top: 96px;
        }
    </style>
    """
    if "</head>" in markup:
        markup = markup.replace("</head>", compatibility_css + "</head>", 1)
    else:
        markup = compatibility_css + markup
    return markup


def inject_developer_nav(markup):
    if ">Developers<" in markup:
        return markup

    developer_link = (
        '<a class="font-label-caps text-label-caps text-on-surface-variant '
        'hover:text-primary transition-colors" href="?page=Developers" '
        'target="_parent">Developers</a>'
    )

    # Most new Stitch screens have "Documentation" in the top nav.
    doc_pattern = re.compile(r'(<a\b[^>]*>\s*Documentation\s*</a>)')
    if doc_pattern.search(markup):
        return doc_pattern.sub(r"\1" + developer_link, markup, count=1)

    about_pattern = re.compile(r'(<a\b[^>]*>\s*About\s*</a>)')
    if about_pattern.search(markup):
        return about_pattern.sub(developer_link + r"\1", markup, count=1)

    return markup


def inject_section_ids(markup):
    replacements = {
        '<section class="bg-surface-base py-section-gap px-margin-desktop">': '<section id="challenge" class="bg-surface-base py-section-gap px-margin-desktop">',
        '<section class="py-section-gap px-margin-desktop">': '<section id="methodology" class="py-section-gap px-margin-desktop">',
        '<section class="bg-primary py-section-gap px-margin-desktop overflow-hidden">': '<section id="modules" class="bg-primary py-section-gap px-margin-desktop overflow-hidden">',
        '<section class="py-section-gap px-margin-desktop bg-surface-base">': '<section id="technology-stack" class="py-section-gap px-margin-desktop bg-surface-base">',
        '<section class="py-section-gap px-margin-desktop bg-surface overflow-x-hidden">': '<section id="research-workflow" class="py-section-gap px-margin-desktop bg-surface overflow-x-hidden">',
        '<header class="mb-gutter">': '<header id="article-metadata" class="mb-gutter">',
        '<label class="font-label-caps text-label-caps text-on-surface-variant">Publisher / domain</label>': '<label id="source-info" class="font-label-caps text-label-caps text-on-surface-variant">Publisher / domain</label>',
        '<!-- Dynamic Graph Visualization Placeholder -->': '<div id="chain-of-custody"></div>\n<!-- Dynamic Graph Visualization Placeholder -->',
        '<!-- Module Status Indicators -->': '<div id="forensic-logs"></div>\n<!-- Module Status Indicators -->',
        '<!-- Footer (Shared Component) -->': '<div id="export-panel"></div>\n<!-- Footer (Shared Component) -->',
        '<section class="mb-section-gap relative overflow-hidden bg-primary p-12 rounded-xl text-on-primary border border-primary shadow-2xl">': '<section id="recommendation" class="mb-section-gap relative overflow-hidden bg-primary p-12 rounded-xl text-on-primary border border-primary shadow-2xl">',
        '<!-- Forensic Modules Grid -->': '<div id="forensic-logs"></div>\n<!-- Forensic Modules Grid -->',
        '<div class="evidence-card bg-surface p-8 border border-border-subtle transition-all duration-300 md:col-span-2">': '<div id="graph-intelligence" class="evidence-card bg-surface p-8 border border-border-subtle transition-all duration-300 md:col-span-2">',
        '<footer class="w-full mt-section-gap bg-surface-base border-t border-border-subtle">': '<footer id="export-report" class="w-full mt-section-gap bg-surface-base border-t border-border-subtle">',
        '<section class="bg-surface-muted py-section-gap border-y border-border-subtle">': '<section id="forensic-pipeline" class="bg-surface-muted py-section-gap border-y border-border-subtle">',
        '<section class="py-section-gap px-margin-desktop max-w-container-max mx-auto">': '<section id="research-goals" class="py-section-gap px-margin-desktop max-w-container-max mx-auto">',
    }
    for old, new in replacements.items():
        markup = markup.replace(old, new, 1)
    return markup


def replace_landing_hero_visual(markup):
    if 'id="hero-visual"' not in markup:
        return markup

    pattern = re.compile(
        r'<!-- Parallax Layered Visual -->\s*<div class="relative hidden lg:block h-\[600px\]" id="hero-visual">.*?</div>\s*</div>\s*</div>\s*</section>',
        re.DOTALL,
    )
    replacement = f"<!-- Stitch-style Verdict Visual -->\n{HERO_VISUAL}\n</div>\n</section>"
    return pattern.sub(replacement, markup, count=1)


def apply_project_content(page, markup):
    replacements = {
        # Home page
        "AI Forensic Intelligence for News Credibility": "Semantic Evidence Network for News Evaluation",
        "Advanced evidence-driven misinformation detection through multimodal neural reasoning. Precision tools for a high-integrity information ecosystem.": "A local research prototype that checks article text, optional images, retrieved evidence, graph context, and LLaMA-3 adjudication before returning a human-readable credibility verdict.",
        "Why misinformation is difficult.": "Why text-only detection is not enough.",
        "Modern disinformation is no longer just simple falsehoods. It is a sophisticated tapestry of deepfakes, synthetic text, and coordinated temporal attacks designed to exploit human cognitive bias.": "A misleading article can be internally consistent while using an image from another event, making unsupported claims, or coming from a weak source history. SENTINEL evaluates those signals together instead of relying on article text alone.",
        "Traditional fact-checking cannot scale to the speed of neural generation. SENTINEL provides the forensic bridge—applying institutional rigor at machine velocity.": "The current demo connects pretrained RoBERTa, CLIP, DPR/FAISS retrieval, NLI scoring, heterogeneous graph reasoning, and Ollama-hosted LLaMA-3 into one explainable pipeline.",
        "READ OUR WHITE PAPER": "REVIEW THE PROJECT README",
        "How SENTINEL investigates.": "How SENTINEL analyzes an article.",
        "We aggregate content across platforms, capturing metadata, visual artifacts, and textual nuance simultaneously.": "The UI accepts article text, optional image evidence, publisher or domain metadata, author notes, and publication date for a single investigation.",
        "LLM-driven modules break down complex narratives into verifiable claims and forensic units.": "spaCy extracts claim-bearing sentences, while RoBERTa and CLIP encode language and visual context into model-ready signals.",
        "Cross-referencing against verified knowledge bases and historical propagation patterns via neural graphs.": "DPR and FAISS retrieve evidence from Wikipedia, Tavily search, and Google Fact Check before RoBERTa-large NLI labels support, contradiction, or neutrality.",
        "Multimodal reconciliation delivers a final credibility score with explicit chain-of-custody documentation.": "The HGT graph and LLaMA-3 constitutional adjudicator combine module outputs into a verdict with evidence, uncertainty, and recommended action.",
        "Multimodal AI": "Multimodal Encoder",
        "Analyzing the interplay between text, image, and video to detect inconsistencies that single-mode models miss.": "RoBERTa-base and OpenCLIP ViT-B/32 fuse article text with image context to flag image-text mismatch.",
        "Graph Neural Reasoning": "Heterogeneous Graph Reasoning",
        "Mapping information flows across the global digital landscape to identify synthetic propagation hubs.": "A PyTorch Geometric HGT reasons over article, author, domain, claim, and entity nodes when relational context is available.",
        "Claim Verification": "RAG Claim Verification",
        "Automated fact-checking against real-time academic databases and trusted primary sources.": "DPR, FAISS, Wikipedia, Tavily, Google Fact Check, and RoBERTa-large NLI produce structured evidence scores.",
        "LLM Adjudication": "Constitutional Adjudication",
        "A final committee of specialized LLMs debating the evidence to ensure a balanced, bias-reduced verdict.": "LLaMA-3 via Ollama performs a three-pass verdict, critique, and revision process using project-specific principles.",
        "PYTORCH CORE": "PYTORCH",
        "NEO4J GRAPH": "TORCH GEOMETRIC",
        "VECTOR DB": "FAISS",
        "KUBERNETES": "STREAMLIT",
        "ZKP AUTH": "OLLAMA",
        "RUST RUNTIME": "SPACY",
        "The Research Workflow": "Current Development Workflow",
        "A rigorous five-stage pipeline for academic-grade verification and evidentiary logging.": "A practical local workflow for demo analysis now, with FakeNewsNet training and ablation studies planned next.",
        "Scanning for anomalous dissemination spikes.": "Load article text, optional image, and metadata through the Streamlit interface.",
        "Isolating synthetic signals and bias markers.": "Compute RoBERTa, CLIP, claim extraction, retrieval, NLI, and graph features.",
        "Triangulating truth across disparate sources.": "Compare extracted claims against retrieved evidence and fact-check sources.",
        "Generating immutable forensic documentation.": "Generate a transparent report with module outputs, verdict confidence, and recommended action.",
        "Ready to deploy forensic intelligence?": "Ready to run a SENTINEL investigation?",
        "Request API Access": "Developer Integration",
        "Contact the Lab": "Read Documentation",
        "Defining the standard for neural forensic analysis in the age of generative misinformation.": "A research and engineering prototype for multimodal fake news detection and explainable adjudication.",
        "Press Office": "Project README",
        "© 2024 SENTINEL FORENSIC INTELLIGENCE. ALL RIGHTS RESERVED.": "SENTINEL research prototype. Built with RoBERTa, CLIP, HGT, FAISS, Streamlit, and Ollama.",

        # Analyze page
        "Case #8821": "Demo Case",
        "Forensic Analysis Mode": "SENTINEL Analysis Mode",
        "Primary Article Content": "Article Text",
        "Paste the full article text for forensic semantic analysis...": "Paste the news article text to analyze with SENTINEL...",
        "Upload Video": "Optional Image",
        "movie": "image_search",
        "Author identification": "Author / byline",
        "Verified / Anonymous": "Known author / anonymous / unknown",
        "Source reliability score": "Source reliability prior",
        "Real-time Visualization / Layer 02": "Module Preview / Layer 02",
        "Evidence Graph Preview": "Evidence Signal Preview",
        "Primary Entity": "Article Node",
        "Semantic Claim": "Claim Node",
        "Knowledge Graph": "HGT Graph",
        "LLM Verifier": "LLaMA-3",
        "Forensic intelligence platform for a post-truth era.": "Streamlit interface for the SENTINEL local research pipeline.",
        "Protocol": "Project",

        # Architecture page
        "Restoring the <br/>Fractured Record.": "SENTINEL System <br/>Architecture.",
        "THE FOUNDATION STORY": "PROJECT ARCHITECTURE",
        "MISSION &amp; ETHOS": "SYSTEM PURPOSE",
        "In an era defined by the rapid dissolution of objective reality, the SENTINEL project was conceived not as a mere tool, but as a digital archive of truth. Our lineage traces back to the early principles of forensic science, where the preservation of the chain of custody was paramount. We apply these classical rigors to the chaotic landscape of modern misinformation.": "SENTINEL is built to evaluate news articles across multiple evidence channels: article text, optional image context, retrieved external evidence, graph relationships, and final language-model adjudication. The goal is not to replace human judgment, but to provide traceable signals for review.",
        "Our mandate is simple yet profound: to provide the infrastructure for intellectual honesty. We do not judge the narrative; we measure the integrity of its architecture. By leveraging high-precision neural networks alongside traditional linguistic analysis, SENTINEL dissects the fabric of digital content to reveal the hidden seams where truth has been manipulated.": "The current implementation connects four modules through pipeline.py: multimodal encoding, RAG claim verification, heterogeneous graph reasoning, and constitutional adjudication. It runs as a local Streamlit demo and currently relies on pretrained weights while dataset-specific training remains planned.",
        "\"The ultimate goal of SENTINEL is to create a world where information is once again a stable currency of public discourse.\"": "\"The goal of SENTINEL is a transparent, multi-signal credibility verdict with evidence that a human reviewer can inspect.\"",
        "The Forensic Pipeline": "The SENTINEL Pipeline",
        "Our multi-layered architecture ensures that every byte of analyzed data undergoes a rigorous verification cycle before being committed to the ledger.": "Each article moves through four connected modules, producing structured evidence scores and an explainable final verdict.",
        "L-01: SIGNAL INGESTION": "M-01: MULTIMODAL ENCODER",
        "High-Fidelity Capture": "RoBERTa + CLIP Fusion",
        "The process begins with the raw capture of metadata and lexical signals across diverse platforms, preserving the original context without alteration.": "Text and optional image evidence are encoded with RoBERTa-base and OpenCLIP ViT-B/32, then fused with cross-modal attention.",
        "L-02: NEURAL TRIAGE": "M-02: RAG + NLI",
        "Linguistic Forensics": "Claim Verification",
        "Proprietary AI models analyze semantic variance, looking for the tell-tale markers of synthetic generation and cross-domain narrative manipulation.": "spaCy extracts claim candidates, DPR/FAISS retrieves evidence, and RoBERTa-large NLI classifies support, contradiction, or neutral evidence.",
        "L-03: IMMUTABLE LEDGER": "M-03/M-04: GRAPH + ADJUDICATOR",
        "Truth Validation": "Graph + Final Verdict",
        "Findings are hashed and committed to our forensic logs, ensuring a permanent, tamper-proof record of the investigation for future researchers.": "PyTorch Geometric HGT adds relational context, then LLaMA-3 via Ollama revises the final verdict through a three-pass constitutional critique.",
        "Research &amp; <br/>Evolution.": "Training &amp; <br/>Evaluation.",
        "\"Decentralizing truth verification through distributed forensic nodes.\"": "\"Fine-tuning and evaluating SENTINEL on FakeNewsNet, NewsCLIPpings, LIAR-PLUS, and VERITE.\"",
        "SEMANTIC STABILITY": "FAKENEWSNET TRAINING",
        "Contextual Drift Monitoring": "Dataset Fine-Tuning",
        "We are developing longitudinal models that track how core facts are eroded over time as they move through different media ecosystems, creating a \"decay score\" for information reliability.": "The immediate next phase is end-to-end training and evaluation on FakeNewsNet splits, moving beyond pretrained-only module behavior.",
        "DISTRIBUTED AUTHENTICITY": "ABLATION STUDIES",
        "Peer-to-Peer Verification": "Module Contribution Tests",
        "The next evolution of SENTINEL involves opening our verification protocols to academic institutions worldwide, creating a global mesh network of investigative rigor.": "Planned ablations will measure the value of Module 1, Module 2, Module 3, and Module 4 against text-only and single-pass baselines.",
        "ETHICAL BOTTLE-NECKING": "CROSS-DOMAIN TESTING",
        "Bias Dampening Models": "Generalization Checks",
        "A critical research goal is the creation of \"neutralizing layers\" within our LLMs that actively subtract ideological flavoring from factual analysis reporting.": "Future evaluation will test PolitiFact-to-GossipCop transfer, VERITE image-text consistency, and calibrated uncertainty reporting.",
        "EST. 2024 / FORENSIC LABS": "LOCAL RESEARCH PROTOTYPE",
        "Subscribe to our quarterly research briefing on information integrity.": "Use the README and requirements.txt for setup, environment, and model-runtime details.",
        "PROTOCOL 88-21": "MODULES 1-4 CONNECTED",

        # Report page
        "SENTINEL | Case #8821 Forensic Analysis": "SENTINEL | Demo Investigation Report",
        "Investigation Active": "Demo Investigation",
        "Verdict: HIGH PROBABILITY OF MISINFORMATION": "Verdict: LIKELY FAKE",
        "SENTINEL cross-referenced 42 unique data points. Analysis confirms coordinated inorganic amplification with direct multimodal visual manipulation.": "This sample report illustrates how SENTINEL presents module evidence: image-text mismatch, contradicted claims, graph signals, and a final LLaMA-3 adjudication.",
        "Restrict propagation until fact-check completion. Mandatory context injection for platform distributors.": "Flag for human review, show evidence context, and avoid automated suppression unless external policy requires it.",
        "The image metadata suggests the photo was captured in 2018 (Prague), while the post text claims it depicts current events in 2024 (Kyiv). Digital artifacting suggests shadow interpolation.": "The multimodal encoder compares article text against the supplied image. High mismatch scores indicate that the visual may not support the article claim.",
        "\"Central Bank reserves have been entirely liquidated as of Tuesday morning.\"": "\"The article makes a factual claim that should be checked against external evidence sources.\"",
        "Sourced counter-evidence from Reuters, Bloomberg, and Official Gov Gazettes.": "Evidence is retrieved through Wikipedia, Tavily search, Google Fact Check, and the local FAISS/DPR retrieval flow.",
        "Reuters Intelligence": "Wikipedia Evidence",
        "Financial Times": "Google Fact Check",
        "Dark Web Crawler": "Tavily Search",
        "ORIGINATES": "NEEDS REVIEW",
        "Coordinated Inauthentic Cluster Detected": "Relational Credibility Signals Available",
        "FORWARD TO HUMAN ANALYST": "FLAG FOR HUMAN REVIEW",
        "Escalate this article to a reviewer with the claim ledger, module probabilities, and adjudicator critique attached.": "Escalate with extracted claims, retrieval evidence, NLI labels, graph score, and the three-pass LLaMA-3 rationale attached.",
    }

    for old, new in replacements.items():
        markup = markup.replace(old, new)

    if page == "Architecture":
        markup = re.sub(
            r'<img class="w-full h-full object-cover transition-transform duration-1000 group-hover:scale-105"[^>]*>',
            '<div class="w-full h-full bg-surface-muted flex items-center justify-center">'
            '<div class="grid grid-cols-2 md:grid-cols-4 gap-6 p-12 text-center">'
            '<div class="bg-white border border-border-subtle p-6"><span class="material-symbols-outlined text-4xl mb-3">article</span><p class="font-label-caps text-label-caps">Article</p></div>'
            '<div class="bg-white border border-border-subtle p-6"><span class="material-symbols-outlined text-4xl mb-3">image_search</span><p class="font-label-caps text-label-caps">Image</p></div>'
            '<div class="bg-white border border-border-subtle p-6"><span class="material-symbols-outlined text-4xl mb-3">hub</span><p class="font-label-caps text-label-caps">Graph</p></div>'
            '<div class="bg-white border border-border-subtle p-6"><span class="material-symbols-outlined text-4xl mb-3">gavel</span><p class="font-label-caps text-label-caps">Verdict</p></div>'
            '</div></div>',
            markup,
            count=1,
        )
        markup = re.sub(
            r'<img class="w-full h-full object-cover"[^>]*>',
            '<div class="w-full h-full flex items-center justify-center bg-surface-muted">'
            '<div class="text-center px-8"><span class="material-symbols-outlined text-5xl mb-4">account_tree</span>'
            '<p class="font-label-caps text-label-caps">Article -> Claims -> Evidence -> HGT -> LLaMA-3</p></div></div>',
            markup,
            count=1,
        )

    return markup


def apply_common_footer(markup):
    footer_pattern = re.compile(r"\s*<footer\b.*?</footer>", re.DOTALL | re.IGNORECASE)
    markup = footer_pattern.sub("", markup)
    if "</body>" in markup:
        return markup.replace("</body>", COMMON_FOOTER + "\n</body>", 1)
    return markup + COMMON_FOOTER


def inject_analyze_behavior(markup):
    if "sentinel-analyze-behavior" in markup:
        return markup

    behavior = """
<style id="sentinel-analyze-behavior-style">
  .sentinel-dropzone-active {
    border-color: #AC8752 !important;
    background-color: rgba(232, 223, 207, 0.72) !important;
  }
  .sentinel-input-error {
    border-color: #ba1a1a !important;
    box-shadow: 0 0 0 1px rgba(186, 26, 26, 0.22) !important;
  }
  .sentinel-toast {
    position: fixed;
    right: 24px;
    bottom: 24px;
    z-index: 9999;
    max-width: 360px;
    border: 1px solid #D5C7AF;
    background: #fff;
    color: #1c1c17;
    padding: 16px 18px;
    box-shadow: 0 24px 60px rgba(4, 4, 3, 0.14);
    font-family: Inter, sans-serif;
    font-size: 14px;
    line-height: 1.45;
  }
</style>
<script id="sentinel-analyze-behavior">
(() => {
  const storageKey = "sentinel.currentInvestigation";

  function normalizedText(node) {
    return (node?.textContent || "").replace(/\\s+/g, " ").trim().toLowerCase();
  }

  function routeTo(page) {
    const url = new URL(window.parent.location.href);
    url.searchParams.set("page", page);
    url.hash = "";
    window.parent.location.href = url.toString();
  }

  function toast(message) {
    document.querySelector(".sentinel-toast")?.remove();
    const node = document.createElement("div");
    node.className = "sentinel-toast";
    node.textContent = message;
    document.body.appendChild(node);
    setTimeout(() => node.remove(), 3200);
  }

  function findButton(label) {
    return [...document.querySelectorAll("button, a")].find((node) => normalizedText(node).includes(label));
  }

  function fields() {
    const inputs = [...document.querySelectorAll("input")];
    return {
      article: document.querySelector("textarea"),
      publisher: inputs.find((node) => (node.placeholder || "").includes("news-network")) || null,
      author: inputs.find((node) => (node.placeholder || "").includes("Known author")) || null,
      date: inputs.find((node) => node.type === "date") || null,
    };
  }

  function setModuleStatus(moduleName, status, state) {
    const cards = [...document.querySelectorAll(".mt-gutter .grid > div, [class*='mt-gutter'] [class*='grid'] > div")];
    const card = cards.find((node) => normalizedText(node).includes(moduleName));
    if (!card) return;
    const statusNode = [...card.querySelectorAll("span")].at(-1);
    const dot = card.querySelector(".rounded-full");
    if (statusNode) statusNode.textContent = status;
    if (dot) {
      dot.classList.remove("bg-green-500", "bg-accent-bronze", "bg-on-surface-variant");
      dot.classList.add(state === "done" ? "bg-green-500" : state === "running" ? "bg-accent-bronze" : "bg-on-surface-variant");
    }
    card.classList.remove("opacity-50");
  }

  function wireDropzone(zone, kind) {
    if (!zone || zone.dataset.sentinelWired) return;
    zone.dataset.sentinelWired = "true";
    const input = document.createElement("input");
    input.type = "file";
    input.accept = kind === "image" ? "image/*" : "*/*";
    input.hidden = true;
    zone.appendChild(input);
    zone.addEventListener("click", () => input.click());
    zone.addEventListener("dragover", (event) => {
      event.preventDefault();
      zone.classList.add("sentinel-dropzone-active");
    });
    zone.addEventListener("dragleave", () => zone.classList.remove("sentinel-dropzone-active"));
    zone.addEventListener("drop", (event) => {
      event.preventDefault();
      zone.classList.remove("sentinel-dropzone-active");
      if (event.dataTransfer.files?.[0]) {
        input.files = event.dataTransfer.files;
        updateFileLabel(zone, event.dataTransfer.files[0]);
      }
    });
    input.addEventListener("change", () => {
      if (input.files?.[0]) updateFileLabel(zone, input.files[0]);
    });
  }

  function updateFileLabel(zone, file) {
    const label = [...zone.querySelectorAll("span")].at(-1);
    if (label) label.textContent = file.name;
    zone.classList.add("sentinel-dropzone-active");
    zone.dataset.fileName = file.name;
    if (file.type.startsWith("image/")) {
      const reader = new FileReader();
      reader.onload = () => {
        zone.style.backgroundImage = `linear-gradient(rgba(253,249,241,.76), rgba(253,249,241,.76)), url("${reader.result}")`;
        zone.style.backgroundSize = "cover";
        zone.style.backgroundPosition = "center";
      };
      reader.readAsDataURL(file);
    }
  }

  function collectPayload() {
    const f = fields();
    return {
      articleText: f.article?.value?.trim() || "",
      publisher: f.publisher?.value?.trim() || "",
      author: f.author?.value?.trim() || "",
      publicationDate: f.date?.value || "",
      imageName: document.querySelector("[data-file-name]")?.dataset.fileName || "",
      createdAt: new Date().toISOString(),
    };
  }

  function runInvestigation() {
    const f = fields();
    const payload = collectPayload();
    if (!payload.articleText) {
      f.article?.classList.add("sentinel-input-error");
      f.article?.focus();
      toast("Paste article text before running the SENTINEL investigation.");
      return;
    }
    f.article?.classList.remove("sentinel-input-error");
    localStorage.setItem(storageKey, JSON.stringify(payload));
    setModuleStatus("multimodal", "Complete", "done");
    setModuleStatus("claim extractor", "Complete", "done");
    setModuleStatus("hgt graph", "Scored", "done");
    setModuleStatus("llama-3", "Queued", "running");
    toast("Investigation prepared. Opening the SENTINEL report...");
    setTimeout(() => routeTo("Report"), 700);
  }

  function resetInvestigation() {
    const f = fields();
    if (f.article) f.article.value = "";
    if (f.publisher) f.publisher.value = "";
    if (f.author) f.author.value = "";
    if (f.date) f.date.value = "";
    document.querySelectorAll("[data-file-name]").forEach((zone) => {
      zone.dataset.fileName = "";
      zone.style.backgroundImage = "";
      zone.classList.remove("sentinel-dropzone-active");
    });
    localStorage.removeItem(storageKey);
    toast("Analysis workspace reset.");
    window.parent.scrollTo({ top: 0, behavior: "smooth" });
  }

  function wireGraphControls() {
    const zoom = findButton("zoom_in");
    const refresh = findButton("refresh");
    const graph = document.querySelector("svg")?.parentElement;
    zoom?.addEventListener("click", (event) => {
      event.preventDefault();
      event.stopPropagation();
      graph?.classList.toggle("scale-105");
      toast("Evidence graph zoom toggled.");
    }, true);
    refresh?.addEventListener("click", (event) => {
      event.preventDefault();
      event.stopPropagation();
      graph?.classList.remove("scale-105");
      setModuleStatus("hgt graph", "Scanning", "running");
      toast("Evidence graph preview refreshed.");
    }, true);
  }

  function init() {
    const dropzones = [...document.querySelectorAll(".group.relative.flex.flex-col.items-center.justify-center")];
    wireDropzone(dropzones[0], "image");
    wireDropzone(dropzones[1], "image");
    findButton("run full investigation")?.addEventListener("click", (event) => {
      event.preventDefault();
      event.stopPropagation();
      runInvestigation();
    }, true);
    findButton("new analysis")?.addEventListener("click", (event) => {
      event.preventDefault();
      event.stopPropagation();
      resetInvestigation();
    }, true);
    wireGraphControls();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
</script>
"""
    if "</body>" in markup:
        return markup.replace("</body>", behavior + "\n</body>", 1)
    return markup + behavior


def inject_auto_resize(markup):
    if "streamlit-auto-height" in markup:
        return markup
    if "</body>" in markup:
        return markup.replace("</body>", AUTO_RESIZE_SCRIPT + "\n</body>", 1)
    return markup + AUTO_RESIZE_SCRIPT


def inject_click_router(markup):
    routes_js = ",\n        ".join(
        f"{key!r}: {target!r}" for key, target in sorted(ROUTE_TARGETS.items())
    )
    router = """
    <script id="streamlit-route-router">
    (() => {
      const routes = {
        __ROUTES__
      };

      function normalizedText(node) {
        return (node.textContent || "").replace(/\\s+/g, " ").trim().toLowerCase();
      }

      function currentPage() {
        const url = new URL(window.parent.location.href);
        return url.searchParams.get("page") || "Home";
      }

      function samePageTarget(target) {
        const url = new URL(target, window.parent.location.href);
        return (url.searchParams.get("page") || "Home") === currentPage();
      }

      function scrollToHash(hash) {
        if (!hash) return;
        const target = document.getElementById(hash.replace("#", ""));
        if (!target) return;
        const offset = 96;
        if (window.frameElement && window.parent) {
          const frameTop = window.frameElement.getBoundingClientRect().top + window.parent.scrollY;
          const targetTop = target.getBoundingClientRect().top + window.scrollY;
          window.parent.scrollTo({
            top: Math.max(0, frameTop + targetTop - offset),
            behavior: "smooth"
          });
          return;
        }
        target.scrollIntoView({ behavior: "smooth", block: "start" });
      }

      function routeTo(target) {
        const targetUrl = new URL(target, window.parent.location.href);
        if (samePageTarget(target) && targetUrl.hash) {
          scrollToHash(targetUrl.hash);
          history.replaceState(null, "", targetUrl.hash);
          return;
        }
        const url = new URL(window.parent.location.href);
        url.search = targetUrl.search;
        url.hash = targetUrl.hash;
        window.parent.location.href = url.toString();
      }

      document.querySelectorAll("a, button").forEach((node) => {
        const key = normalizedText(node);
        const target = routes[key] || Object.entries(routes).find(([label]) => key.includes(label))?.[1];
        if (!target) return;
        if (node.tagName === "A") {
          node.setAttribute("href", target);
          node.setAttribute("target", "_parent");
        }
        node.style.cursor = "pointer";
        node.addEventListener("click", (event) => {
          event.preventDefault();
          event.stopPropagation();
          routeTo(target);
        }, true);
      });

      const parentHash = new URL(window.parent.location.href).hash;
      if (parentHash) {
        requestAnimationFrame(() => scrollToHash(parentHash));
      }
    })();
    </script>
    """.replace("__ROUTES__", routes_js)

    if "</body>" in markup:
        return markup.replace("</body>", router + "</body>", 1)
    return markup + router


def route_nav_links(markup):
    for key, href in ROUTE_TARGETS.items():
        label = key.title()
        pattern = re.compile(r'(<a\b[^>]*?)href="[^"]*"([^>]*>\s*' + re.escape(label) + r"\s*</a>)", re.I)
        markup = pattern.sub(rf'\1href="{href}" target="_parent"\2', markup)

    return markup


def load_stitch_page(page):
    path = PAGE_FILES.get(page)
    if not path or not path.exists():
        markup = themed_fallback_page(page)
        markup = apply_common_footer(markup)
        markup = route_nav_links(markup)
        markup = inject_click_router(markup)
        markup = inject_auto_resize(markup)
        return markup

    markup = path.read_text(encoding="utf-8")
    markup = clean_stitch_html(markup)
    markup = inject_developer_nav(markup)
    markup = inject_section_ids(markup)
    if page == "Home":
        markup = replace_landing_hero_visual(markup)
    markup = apply_project_content(page, markup)
    markup = apply_common_footer(markup)
    markup = route_nav_links(markup)
    if page == "Analyze":
        markup = inject_analyze_behavior(markup)
    markup = inject_click_router(markup)
    markup = inject_auto_resize(markup)
    return markup


def themed_fallback_page(page):
    if page == "Developers":
        title = "Developer Integration"
        eyebrow = "SENTINEL ENGINEERING"
        body = "Integration notes for the local SENTINEL pipeline, Streamlit demo, model runtime, and future API boundary."
        cards = [
            ("account_tree", "Pipeline Contract", "`pipeline.run_sentinel(article_text, image_path, has_image, models)` returns the investigation payload."),
            ("schema", "Result Schema", "Reports consume Module 1 probabilities, Module 2 claim evidence, Module 3 graph scores, and Module 4 adjudicator passes."),
            ("api", "Planned Service Layer", "A future FastAPI wrapper can expose `/analyze`, `/health`, and `/report/{id}` without changing the module contract."),
            ("deployed_code", "Local Runtime", "Run Streamlit for the demo, keep Ollama serving llama3 locally, and configure Tavily plus Google Fact Check keys in `.env`."),
        ]
    elif page == "Ethics":
        title = "Ethics & Bias"
        eyebrow = "REVIEW PRINCIPLES"
        body = "SENTINEL is an evidence assistant, not an automatic truth authority. Its outputs should support careful human review and clearly communicate uncertainty."
        cards = [
            ("fact_check", "Evidence Fidelity", "The final verdict must not overrule retrieved evidence or NLI labels without explicitly explaining uncertainty."),
            ("balance", "Bias vs. Falsehood", "Factually accurate but politically biased writing should not be labeled fake solely because of tone or framing."),
            ("visibility", "Modality Disclosure", "Image-text mismatch, missing image evidence, and absent retrieval evidence should be shown separately."),
            ("person_check", "Human Review", "High-impact decisions should keep a reviewer in the loop, especially when live retrieval is incomplete."),
        ]
    elif page == "Privacy":
        title = "Privacy Policy"
        eyebrow = "LOCAL DATA HANDLING"
        body = "The current SENTINEL demo is intended for local research use. Treat submitted article text, images, metadata, and verdict payloads as investigation data."
        cards = [
            ("lock", "Local Files", "Do not commit article samples, uploaded images, generated reports, or `.env` credentials to source control."),
            ("key", "API Keys", "`TAVILY_API_KEY` and `GOOGLE_FACT_CHECK_KEY` belong in `.env`; `.env` should remain ignored by Git."),
            ("travel_explore", "Live Retrieval", "External retrieval providers may receive search queries derived from extracted claims during analysis."),
            ("delete", "Retention", "For production use, add explicit retention, deletion, audit logging, and access-control policies around investigations."),
        ]
    elif page == "Terms":
        title = "Terms of Lab Use"
        eyebrow = "RESEARCH SYSTEM LIMITS"
        body = "SENTINEL is a research prototype using pretrained model components. Its verdicts are best interpreted as structured decision support, not final moderation decisions."
        cards = [
            ("science", "Prototype Status", "Modules 1-4 are connected, but FakeNewsNet fine-tuning and ablation studies are still planned work."),
            ("psychology", "Model Limits", "RoBERTa, CLIP, NLI, HGT, and LLaMA-3 can be wrong, stale, overconfident, or sensitive to incomplete input."),
            ("manage_search", "Evidence Limits", "No retrieved evidence is a signal to inspect, not proof that a claim is false."),
            ("gavel", "Responsible Use", "Use reports for review, education, experimentation, and research validation before any real-world enforcement."),
        ]
    elif page == "Contact":
        title = "Contact Lab"
        eyebrow = "PROJECT CONTACT"
        body = "Use this page as the project handoff point for collaborators, reviewers, and future deployment work around SENTINEL."
        cards = [
            ("integration_instructions", "Integration Help", "Review `pipeline.py`, `app.py`, and `requirements.txt` for the current local workflow and module boundaries."),
            ("bug_report", "Issue Reports", "When reporting a problem, include the page, input type, expected behavior, traceback, and whether Ollama/API keys were available."),
            ("dataset", "Training Work", "Next collaboration areas include FakeNewsNet fine-tuning, NewsCLIPpings/VERITE checks, and ablation evaluation."),
            ("terminal", "Local Demo", "Run `streamlit run app.py` and keep Ollama serving `llama3` before testing the full adjudication flow."),
        ]
    else:
        title = "SENTINEL Documentation"
        eyebrow = "PROJECT DOCUMENTATION"
        body = "Setup and operating notes for the current SENTINEL research prototype."
        cards = [
            ("terminal", "Local Run", "Create the Python 3.10 environment, install `requirements.txt`, download `en_core_web_sm`, then run `streamlit run app.py`."),
            ("key", "API Keys", "Set `TAVILY_API_KEY` and `GOOGLE_FACT_CHECK_KEY` in `.env` for live retrieval and fact-check evidence."),
            ("memory", "Model Runtime", "Install Ollama, run `ollama serve`, and pull `llama3` for the constitutional adjudicator."),
            ("science", "Current Status", "Modules 1-4 are connected with pretrained weights. FakeNewsNet fine-tuning and ablation studies are planned next."),
        ]

    card_html = "\n".join(
        f"""
        <div class="difference-card p-lg bg-surface-container-lowest border border-outline-variant rounded-lg">
            <span class="material-symbols-outlined text-3xl mb-md text-on-tertiary-container">{icon}</span>
            <h3 class="text-headline-sm font-headline-sm mb-xs">{heading}</h3>
            <p class="text-body-sm font-body-sm text-on-surface-variant">{text}</p>
        </div>
        """
        for icon, heading, text in cards
    )

    return f"""
    <!DOCTYPE html>
    <html class="scroll-smooth" lang="en">
    <head>
        <base target="_parent">
        <meta charset="utf-8"/>
        <meta content="width=device-width, initial-scale=1.0" name="viewport"/>
        <title>{title}</title>
        <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
        <link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400..800;1,400..800&family=IBM+Plex+Sans:wght@300;400;600&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet"/>
        <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet"/>
        <script>
        tailwind.config = {{
            theme: {{
                extend: {{
                    colors: {{
                        background: "#fdf9f1",
                        surface: "#fdf9f1",
                        "surface-base": "#F4F0E8",
                        "surface-muted": "#E8DFCF",
                        "surface-container-lowest": "#ffffff",
                        primary: "#040403",
                        "primary-container": "#1e1e1a",
                        "on-primary": "#ffffff",
                        "on-surface": "#1c1c17",
                        "on-surface-variant": "#474740",
                        "outline-variant": "#c8c7be",
                        "border-subtle": "#D5C7AF",
                        "accent-bronze": "#AC8752",
                    }},
                    spacing: {{
                        gutter: "32px",
                        unit: "8px",
                        "margin-desktop": "64px",
                        "section-gap": "120px",
                        "container-max": "1440px",
                    }},
                    fontFamily: {{
                        "display-lg": ["EB Garamond", "serif"],
                        "headline-xl": ["EB Garamond", "serif"],
                        "headline-md": ["EB Garamond", "serif"],
                        "body-lg": ["Inter", "sans-serif"],
                        "body-md": ["Inter", "sans-serif"],
                        "label-caps": ["IBM Plex Sans", "sans-serif"],
                    }},
                    fontSize: {{
                        "display-lg": ["64px", {{"lineHeight": "1.1", "fontWeight": "500"}}],
                        "headline-xl": ["48px", {{"lineHeight": "1.2", "fontWeight": "500"}}],
                        "headline-md": ["32px", {{"lineHeight": "1.3", "fontWeight": "500"}}],
                        "body-lg": ["18px", {{"lineHeight": "1.6", "fontWeight": "400"}}],
                        "body-md": ["16px", {{"lineHeight": "1.5", "fontWeight": "400"}}],
                        "label-caps": ["12px", {{"lineHeight": "1.2", "letterSpacing": "0.1em", "fontWeight": "600"}}],
                    }},
                }}
            }}
        }}
        </script>
        <style>
            body {{ font-family: Inter, sans-serif; background: #fdf9f1; color: #1c1c17; }}
            .material-symbols-outlined {{ font-variation-settings: 'FILL' 0, 'wght' 300, 'GRAD' 0, 'opsz' 24; }}
            .difference-card {{ transition: all .25s ease; }}
            .difference-card:hover {{ transform: translateY(-4px); border-color: #AC8752; }}
        </style>
    </head>
    <body class="bg-background text-on-surface">
        <main class="px-margin-desktop pt-section-gap pb-section-gap max-w-container-max mx-auto">
            <section class="border-b border-border-subtle pb-16 mb-20">
                <span class="font-label-caps text-label-caps text-accent-bronze mb-6 block">{eyebrow}</span>
                <h1 class="font-display-lg text-display-lg text-primary mb-8">{title}</h1>
                <p class="font-body-lg text-body-lg text-on-surface-variant max-w-3xl">{body}</p>
            </section>
            <section id="ethics" class="grid grid-cols-1 md:grid-cols-4 gap-gutter">
                {card_html}
            </section>
            <section id="privacy" class="mt-20 border-t border-border-subtle pt-12">
                <h2 class="font-headline-md text-headline-md text-primary mb-4">Data Handling</h2>
                <p class="font-body-md text-body-md text-on-surface-variant max-w-3xl">SENTINEL is designed as a local research demo. Article text, optional image files, and generated verdict payloads should be treated as investigation data and kept out of version control.</p>
            </section>
            <section id="terms" class="mt-12 border-t border-border-subtle pt-12">
                <h2 class="font-headline-md text-headline-md text-primary mb-4">Research Use</h2>
                <p class="font-body-md text-body-md text-on-surface-variant max-w-3xl">The current system is not a production moderation engine. Verdicts should be reviewed by humans, especially when live retrieval is incomplete or model confidence is uncertain.</p>
            </section>
        </main>
        <footer class="bg-surface-base border-t border-border-subtle">
            <div class="flex justify-between items-center px-margin-desktop py-8 max-w-container-max mx-auto">
                <span class="font-headline-md text-headline-md text-primary">SENTINEL</span>
                <span class="font-label-caps text-label-caps text-on-surface-variant">Research Prototype</span>
            </div>
        </footer>
    </body>
    </html>
    """


hide_streamlit_shell()
page = current_page()
render_host_nav(page)
html = load_stitch_page(page)
components.html(html, height=PAGE_HEIGHTS.get(page, 2200), scrolling=False)
