import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import random

# ── Page Config ──────────────────────────────────────
st.set_page_config(
    page_title="Cloud Computing Dashboard",
    page_icon="☁️",
    layout="wide"
)

# ── Title ─────────────────────────────────────────────
st.title("☁️ Cloud Computing Interactive Dashboard")
st.markdown("**Built by Atharva Kadwe | BSc Computer Science @ BSBI Berlin**")
st.markdown("Explore Cloud Computing concepts, market trends and service comparisons interactively!")
st.markdown("---")

# ── Sidebar Navigation ────────────────────────────────
st.sidebar.title("📚 Navigation")
page = st.sidebar.radio(
    "Choose a section:",
    [
        "🏠 Overview",
        "☁️ Cloud Service Models",
        "🏢 Cloud Providers Comparison",
        "📈 Market Growth Trends",
        "🔒 Cloud Security",
        "💰 Cost Calculator",
        "🧠 Quiz"
    ]
)

# ══════════════════════════════════════════════════════
# PAGE 1 — OVERVIEW
# ══════════════════════════════════════════════════════
if page == "🏠 Overview":
    st.header("🏠 What is Cloud Computing?")

    st.info("""
    **Cloud Computing** is the delivery of computing services — including 
    servers, storage, databases, networking, software, analytics, and 
    intelligence — over the internet ('the cloud') to offer faster 
    innovation, flexible resources, and economies of scale.
    """)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("☁️ Global Cloud Market", "$670B", "+21% YoY")
    with col2:
        st.metric("🏢 Cloud Providers", "3 Major", "AWS, Azure, GCP")
    with col3:
        st.metric("🔒 Uptime SLA", "99.99%", "Industry Standard")
    with col4:
        st.metric("🌍 Data Centers", "10,000+", "Worldwide")

    st.markdown("---")

    st.subheader("⚡ Key Benefits of Cloud Computing")

    col5, col6, col7 = st.columns(3)
    with col5:
        st.success("💰 **Cost Efficiency**\n\nPay only for what you use. No upfront hardware investment required.")
    with col6:
        st.success("📈 **Scalability**\n\nScale resources up or down instantly based on demand.")
    with col7:
        st.success("🌍 **Global Access**\n\nAccess your data and apps from anywhere with internet connection.")

    col8, col9, col10 = st.columns(3)
    with col8:
        st.success("🔒 **Security**\n\nEnterprise-grade security with encryption and compliance tools.")
    with col9:
        st.success("⚡ **Speed**\n\nDeploy in minutes instead of weeks with self-service resources.")
    with col10:
        st.success("🔄 **Disaster Recovery**\n\nAutomatic backups and recovery options built in.")

    st.markdown("---")

    # Cloud adoption donut chart
    st.subheader("📊 Cloud Adoption by Industry (2026)")
    industry_data = pd.DataFrame({
        "Industry": ["Finance", "Healthcare", "Retail", "Manufacturing",
                     "Education", "Government", "Media", "Others"],
        "Adoption %": [94, 87, 91, 78, 82, 71, 89, 65]
    })
    fig = px.bar(
        industry_data, x="Industry", y="Adoption %",
        color="Adoption %",
        color_continuous_scale="Blues",
        title="Cloud Adoption Rate by Industry (%)"
    )
    st.plotly_chart(fig, use_container_width=True)

# ══════════════════════════════════════════════════════
# PAGE 2 — CLOUD SERVICE MODELS
# ══════════════════════════════════════════════════════
elif page == "☁️ Cloud Service Models":
    st.header("☁️ Cloud Service Models")

    tab1, tab2, tab3 = st.tabs(["🏗️ IaaS", "🛠️ PaaS", "💻 SaaS"])

    with tab1:
        st.subheader("Infrastructure as a Service (IaaS)")
        st.markdown("""
        **What it is:** Provides virtualized computing infrastructure 
        over the internet — servers, storage, networking.

        **You manage:** Applications, Data, Runtime, Middleware, OS
        **Provider manages:** Virtualization, Servers, Storage, Networking

        **Best for:** IT administrators, developers who need full control
        """)
        col1, col2 = st.columns(2)
        with col1:
            st.info("**Examples:**\n- AWS EC2\n- Microsoft Azure VMs\n- Google Compute Engine\n- DigitalOcean Droplets")
        with col2:
            st.success("**Advantages:**\n- Full control\n- Highly flexible\n- Pay per use\n- No hardware maintenance")

    with tab2:
        st.subheader("Platform as a Service (PaaS)")
        st.markdown("""
        **What it is:** Provides a platform for developers to build, 
        test, and deploy applications without managing infrastructure.

        **You manage:** Applications, Data
        **Provider manages:** Everything else (OS, Runtime, Servers...)

        **Best for:** Developers who want to focus on coding only
        """)
        col1, col2 = st.columns(2)
        with col1:
            st.info("**Examples:**\n- Google App Engine\n- Heroku\n- Microsoft Azure App Service\n- AWS Elastic Beanstalk")
        with col2:
            st.success("**Advantages:**\n- Faster development\n- Less infrastructure work\n- Built-in tools\n- Easy scaling")

    with tab3:
        st.subheader("Software as a Service (SaaS)")
        st.markdown("""
        **What it is:** Delivers fully functional software applications 
        over the internet on a subscription basis.

        **You manage:** Nothing — just use the software!
        **Provider manages:** Everything

        **Best for:** End users and businesses wanting ready-to-use software
        """)
        col1, col2 = st.columns(2)
        with col1:
            st.info("**Examples:**\n- Google Workspace\n- Microsoft 365\n- Salesforce\n- Zoom\n- Slack\n- Dropbox")
        with col2:
            st.success("**Advantages:**\n- No installation\n- Automatic updates\n- Access anywhere\n- Subscription pricing")

    st.markdown("---")

    # Responsibility comparison
    st.subheader("📊 Responsibility Model Comparison")
    resp_data = pd.DataFrame({
        "Layer": ["Application", "Data", "Runtime",
                  "Middleware", "OS", "Virtualization",
                  "Servers", "Storage", "Networking"],
        "IaaS (You manage)": [1, 1, 1, 1, 1, 0, 0, 0, 0],
        "PaaS (You manage)": [1, 1, 0, 0, 0, 0, 0, 0, 0],
        "SaaS (You manage)": [0, 0, 0, 0, 0, 0, 0, 0, 0]
    })

    fig2 = px.imshow(
        resp_data.set_index("Layer")[["IaaS (You manage)",
                                      "PaaS (You manage)",
                                      "SaaS (You manage)"]],
        color_continuous_scale=["#2ECC71", "#E74C3C"],
        title="Green = Provider Manages | Red = You Manage",
        aspect="auto"
    )
    st.plotly_chart(fig2, use_container_width=True)

# ══════════════════════════════════════════════════════
# PAGE 3 — CLOUD PROVIDERS
# ══════════════════════════════════════════════════════
elif page == "🏢 Cloud Providers Comparison":
    st.header("🏢 Major Cloud Providers Comparison")

    # Market share pie
    market_data = pd.DataFrame({
        "Provider": ["AWS", "Microsoft Azure", "Google Cloud",
                     "Alibaba Cloud", "Others"],
        "Market Share %": [32, 23, 12, 4, 29]
    })

    col1, col2 = st.columns(2)
    with col1:
        fig = px.pie(
            market_data,
            values="Market Share %",
            names="Provider",
            title="Cloud Market Share 2026",
            color_discrete_sequence=px.colors.sequential.Blues_r
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("🏆 Provider Strengths")
        st.info("**☁️ AWS (Amazon)**\n- Largest provider\n- Most services (200+)\n- Best for startups & enterprise\n- S3, EC2, Lambda")
        st.warning("**🔷 Microsoft Azure**\n- Best for enterprises\n- Deep Microsoft integration\n- Best for hybrid cloud\n- Office 365 integration")
        st.success("**🔴 Google Cloud**\n- Best for AI & ML\n- Kubernetes pioneer\n- Competitive pricing\n- BigQuery, TensorFlow")

    # Feature comparison radar
    st.subheader("📊 Feature Comparison")
    categories = ["Pricing", "Services", "AI/ML", "Security",
                  "Support", "Global Reach"]
    fig_radar = go.Figure()

    fig_radar.add_trace(go.Scatterpolar(
        r=[8, 9, 8, 9, 8, 9], theta=categories,
        fill="toself", name="AWS", line_color="#FF9900"
    ))
    fig_radar.add_trace(go.Scatterpolar(
        r=[7, 8, 8, 9, 9, 8], theta=categories,
        fill="toself", name="Azure", line_color="#0078D4"
    ))
    fig_radar.add_trace(go.Scatterpolar(
        r=[9, 7, 9, 8, 7, 8], theta=categories,
        fill="toself", name="Google Cloud", line_color="#EA4335"
    ))

    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 10])),
        showlegend=True,
        title="Cloud Provider Feature Comparison (Score out of 10)"
    )
    st.plotly_chart(fig_radar, use_container_width=True)

# ══════════════════════════════════════════════════════
# PAGE 4 — MARKET GROWTH
# ══════════════════════════════════════════════════════
elif page == "📈 Market Growth Trends":
    st.header("📈 Cloud Computing Market Growth")

    growth_data = pd.DataFrame({
        "Year": [2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026],
        "Market Size ($B)": [227, 273, 332, 405, 480, 563, 616, 670],
        "AWS ($B)": [35, 45, 62, 80, 91, 98, 107, 115],
        "Azure ($B)": [18, 26, 38, 52, 64, 73, 84, 95],
        "GCP ($B)": [8, 13, 19, 26, 33, 39, 45, 52]
    })

    fig1 = px.line(
        growth_data, x="Year",
        y="Market Size ($B)",
        title="Global Cloud Market Size 2019-2026 ($B)",
        markers=True,
        line_shape="spline",
        color_discrete_sequence=["#1A5276"]
    )
    fig1.update_traces(line_width=3)
    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.line(
        growth_data, x="Year",
        y=["AWS ($B)", "Azure ($B)", "GCP ($B)"],
        title="Top 3 Cloud Providers Revenue Growth ($B)",
        markers=True,
        color_discrete_sequence=["#FF9900", "#0078D4", "#EA4335"]
    )
    st.plotly_chart(fig2, use_container_width=True)

    # Growth metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("📈 2026 Market Size", "$670B", "+$54B vs 2025")
    with col2:
        st.metric("🚀 YoY Growth Rate", "21%", "Consistent growth")
    with col3:
        st.metric("🔮 2030 Forecast", "$1.2T", "+79% from 2026")

# ══════════════════════════════════════════════════════
# PAGE 5 — SECURITY
# ══════════════════════════════════════════════════════
elif page == "🔒 Cloud Security":
    st.header("🔒 Cloud Security")

    st.warning("""
    **Cloud Security** refers to the set of policies, technologies, 
    applications, and controls used to protect virtualized IP, data, 
    applications, services, and the associated infrastructure of cloud computing.
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🛡️ Key Security Measures")
        measures = {
            "Encryption": 95,
            "Identity & Access Management": 91,
            "Firewall Protection": 88,
            "Multi-Factor Authentication": 85,
            "Data Loss Prevention": 79,
            "Security Monitoring": 82,
            "Compliance & Auditing": 76
        }
        fig = px.bar(
            x=list(measures.values()),
            y=list(measures.keys()),
            orientation="h",
            title="Cloud Security Adoption Rate (%)",
            color=list(measures.values()),
            color_continuous_scale="Blues"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("⚠️ Top Cloud Security Threats")
        st.error("🔑 **Misconfiguration** — #1 cause of cloud breaches")
        st.error("🎣 **Phishing & Social Engineering** — Credential theft")
        st.error("🔓 **Insecure APIs** — Exposed endpoints")
        st.error("👤 **Insider Threats** — Malicious employees")
        st.error("🦠 **Malware & Ransomware** — Data encryption attacks")
        st.error("☁️ **Account Hijacking** — Stolen credentials")

        st.subheader("✅ Best Practices")
        st.success("✅ Use strong passwords + MFA always")
        st.success("✅ Encrypt data at rest and in transit")
        st.success("✅ Regular security audits")
        st.success("✅ Principle of least privilege")
        st.success("✅ Monitor logs and alerts 24/7")

# ══════════════════════════════════════════════════════
# PAGE 6 — COST CALCULATOR
# ══════════════════════════════════════════════════════
elif page == "💰 Cost Calculator":
    st.header("💰 Cloud Cost Estimator")
    st.markdown("Estimate your monthly cloud computing costs!")

    col1, col2 = st.columns(2)

    with col1:
        provider = st.selectbox(
            "Select Cloud Provider",
            ["AWS", "Microsoft Azure", "Google Cloud"]
        )
        instances = st.slider("Number of Virtual Machines", 1, 50, 5)
        storage_tb = st.slider("Storage Required (TB)", 1, 100, 10)
        bandwidth_tb = st.slider("Monthly Bandwidth (TB)", 1, 50, 5)
        support = st.selectbox(
            "Support Plan",
            ["Basic (Free)", "Developer ($29/mo)",
             "Business ($100/mo)", "Enterprise ($15,000/mo)"]
        )

    with col2:
        # Cost calculation
        base_prices = {"AWS": 0.10, "Microsoft Azure": 0.095,
                       "Google Cloud": 0.088}
        storage_prices = {"AWS": 0.023, "Microsoft Azure": 0.02,
                          "Google Cloud": 0.020}
        bandwidth_prices = {"AWS": 0.09, "Microsoft Azure": 0.087,
                            "Google Cloud": 0.08}
        support_costs = {
            "Basic (Free)": 0,
            "Developer ($29/mo)": 29,
            "Business ($100/mo)": 100,
            "Enterprise ($15,000/mo)": 15000
        }

        vm_cost = instances * base_prices[provider] * 730
        storage_cost = storage_tb * 1024 * storage_prices[provider]
        bandwidth_cost = bandwidth_tb * 1024 * bandwidth_prices[provider]
        support_cost = support_costs[support]
        total = vm_cost + storage_cost + bandwidth_cost + support_cost

        st.subheader("💵 Cost Breakdown")
        st.metric("🖥️ Virtual Machines", f"${vm_cost:,.2f}/mo")
        st.metric("💾 Storage", f"${storage_cost:,.2f}/mo")
        st.metric("🌐 Bandwidth", f"${bandwidth_cost:,.2f}/mo")
        st.metric("🛎️ Support", f"${support_cost:,.2f}/mo")
        st.markdown("---")
        st.metric("💰 TOTAL MONTHLY COST",
                  f"${total:,.2f}",
                  f"€{total * 0.92:,.2f} EUR")
        st.metric("📅 Annual Cost",
                  f"${total * 12:,.2f}",
                  f"€{total * 12 * 0.92:,.2f} EUR")

        # Pie breakdown
        fig = px.pie(
            values=[vm_cost, storage_cost,
                    bandwidth_cost, max(support_cost, 1)],
            names=["VMs", "Storage", "Bandwidth", "Support"],
            title=f"Cost Distribution — {provider}",
            color_discrete_sequence=px.colors.sequential.Blues_r
        )
        st.plotly_chart(fig, use_container_width=True)

# ══════════════════════════════════════════════════════
# PAGE 7 — QUIZ
# ══════════════════════════════════════════════════════
elif page == "🧠 Quiz":
    st.header("🧠 Cloud Computing Quiz")
    st.markdown("Test your cloud computing knowledge!")

    questions = [
        {
            "q": "What does IaaS stand for?",
            "options": ["Internet as a Service",
                        "Infrastructure as a Service",
                        "Integration as a Service",
                        "Intelligence as a Service"],
            "answer": "Infrastructure as a Service"
        },
        {
            "q": "Which company owns AWS?",
            "options": ["Microsoft", "Google", "Amazon", "IBM"],
            "answer": "Amazon"
        },
        {
            "q": "What is the largest cloud provider by market share?",
            "options": ["Microsoft Azure", "Google Cloud",
                        "AWS", "Alibaba Cloud"],
            "answer": "AWS"
        },
        {
            "q": "Which service model requires the least management from the user?",
            "options": ["IaaS", "PaaS", "SaaS", "On-premise"],
            "answer": "SaaS"
        },
        {
            "q": "What is the #1 cause of cloud security breaches?",
            "options": ["Hacking", "Misconfiguration",
                        "Weak passwords", "Malware"],
            "answer": "Misconfiguration"
        }
    ]

    score = 0
    answers = []

    for i, q in enumerate(questions):
        st.subheader(f"Q{i+1}: {q['q']}")
        answer = st.radio(
            f"Select answer for Q{i+1}:",
            q["options"],
            key=f"q{i}",
            index=None
        )
        answers.append((answer, q["answer"]))
        st.markdown("")

    if st.button("🎯 Submit Quiz", type="primary"):
        score = sum(1 for a, correct in answers if a == correct)
        st.markdown("---")

        if score == 5:
            st.balloons()
            st.success(f"🏆 Perfect Score! {score}/5 — Cloud Expert!")
        elif score >= 3:
            st.success(f"✅ Good job! {score}/5 — Keep learning!")
        else:
            st.error(f"❌ Score: {score}/5 — Review the concepts above!")

        for i, (answer, correct) in enumerate(answers):
            if answer == correct:
                st.success(f"Q{i+1}: ✅ Correct!")
            else:
                st.error(f"Q{i+1}: ❌ Wrong — Correct answer: {correct}")

st.markdown("---")
st.caption("Made with ❤️ by Atharva Kadwe | "
           "BSc Computer Science @ BSBI Berlin | "
           "GitHub: github.com/atharva-kadwe")