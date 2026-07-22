import streamlit as st
import plotly.graph_objects as go
 
# ---------- CONFIG ----------
st.set_page_config(page_title="Coursera Career Interest Quiz", layout="centered")
 
TOP_N_RESULTS = 5   # how many role recommendations to show
TOP_N_TAGS = 8       # how many top interest tags to chart
 
# ---------- ROLE DATA ----------
# Each role has a short description and a list of canonical "interest tags"
# (normalized from the raw "Great if you like" categories you provided —
# e.g. "Problem-solving" / "Solving complex problems" were merged into
# "Problem solving"; "Collaborating" / "Collaborating with others" into
# "Collaboration"; etc. so the same underlying skill scores consistently
# across roles.)
ROLES = {
    "Data Manager": {
        "description": "Oversee the proper handling, processing, and storage of data to ensure accessibility, reliability, and timeliness for its users.",
        "tags": ["Managing data", "Data integrity", "Decision making"],
    },
    "Python Developer": {
        "description": "Write and debug Python code for diverse software applications, from web apps to data analysis.",
        "tags": ["Writing code", "Problem solving", "Data analysis"],
    },
    "Graphic Designer": {
        "description": "Blend art, typography, color, and layout to create engaging and effective designs.",
        "tags": ["Visual communication", "Creativity", "Art & visual design"],
    },
    "Junior Software Developer": {
        "description": "Assist the development team by learning the codebase, writing code, fixing bugs, and gathering user feedback.",
        "tags": ["Problem solving", "Collaboration", "User experience"],
    },
    "Content Creator": {
        "description": "Develop and produce engaging digital content to connect with and inform a target audience.",
        "tags": ["Creativity", "Collaboration", "Storytelling"],
    },
    "Business Analyst": {
        "description": "Bridge business needs and technical solutions to drive company goals and improvements.",
        "tags": ["Problem solving", "Collaboration", "Data analysis"],
    },
    "Medical Office Manager": {
        "description": "Oversee daily operations, budget, staff management, and patient care in a healthcare facility.",
        "tags": ["Managing operations", "Administrative work", "Problem solving"],
    },
    "Medical Biller": {
        "description": "Manage and process financial transactions, insurance claims, and patient billing for healthcare services.",
        "tags": ["Data analysis", "Administrative work", "Healthcare"],
    },
    "Public Relations Specialist": {
        "description": "Manage an organization's public image through strategic communications and media relations.",
        "tags": ["Storytelling", "Building relationships", "Communication"],
    },
    "Mobile App Developer": {
        "description": "Build, test, and update user-friendly apps, collaborating with teams and staying current with tech trends.",
        "tags": ["Creative challenges", "User experience", "Mobile technology"],
    },
    "Program Manager": {
        "description": "Manage multiple projects to meet strategic goals, budgets, deadlines, and quality standards.",
        "tags": ["Organization & planning", "Leadership", "Strategic planning"],
    },
    "Personal Trainer": {
        "description": "Help clients achieve health and fitness goals through tailored exercise programs and motivation.",
        "tags": ["Teaching & coaching", "Building relationships", "Health & fitness"],
    },
    "Insurance Sales Agent": {
        "description": "Connect clients with tailored insurance solutions and generate new business through outreach.",
        "tags": ["Helping people", "Communication", "Networking"],
    },
    "Game Designer": {
        "description": "Create engaging gaming experiences by designing gameplay, storylines, characters, and environments.",
        "tags": ["Creativity", "Problem solving", "Writing code"],
    },
    "Product Manager": {
        "description": "Oversee a product's lifecycle from conception to launch, collaborating with engineering and business teams.",
        "tags": ["Collaboration", "Problem solving", "Analytical thinking"],
    },
    "Data Analyst": {
        "description": "Collect, organize, and transform data to make informed decisions.",
        "tags": ["Attention to detail", "Problem solving", "Working with numbers"],
    },
    "Project Manager": {
        "description": "Oversee the planning and execution of projects to ensure they're successful.",
        "tags": ["Leadership", "Problem solving", "Communication"],
    },
    "Cybersecurity Professional": {
        "description": "Develop strategies to protect organizations from cyber-attacks and disruptions.",
        "tags": ["Problem solving", "Technical challenges", "Attention to detail"],
    },
    "UX Designer": {
        "description": "Make digital and physical products easier and more enjoyable to use.",
        "tags": ["Understanding people", "Creativity", "Problem solving"],
    },
    "IT Support Specialist": {
        "description": "Evaluate and troubleshoot technology issues so equipment runs smoothly.",
        "tags": ["Helping people", "Problem solving", "Troubleshooting"],
    },
    "Digital Marketer": {
        "description": "Define and develop digital strategies to deliver business growth through online channels.",
        "tags": ["Working with numbers", "Understanding people", "Problem solving"],
    },
    "Data Scientist": {
        "description": "Extract and analyze data to make informed business decisions.",
        "tags": ["Working with numbers", "Intellectual curiosity", "Communication"],
    },
    "Bookkeeper": {
        "description": "Record financial transactions and manage financial records.",
        "tags": ["Working with numbers", "Attention to detail", "Organization & planning"],
    },
    "Front-End Developer": {
        "description": "Design and develop the look, feel, function, and user experience of a website.",
        "tags": ["Problem solving", "Creativity", "User experience"],
    },
    "Social Media Marketer": {
        "description": "Establish, build, and manage a company's social media presence.",
        "tags": ["Engaging with people", "Following trends", "Creativity"],
    },
    "Supply Chain Analyst": {
        "description": "Streamline supply chain operations through data analysis, issue resolution, and relationship building.",
        "tags": ["Data analysis", "Working with people", "Problem solving"],
    },
    "Business Intelligence Analyst": {
        "description": "Make data-driven decisions through SQL-based extraction, dashboards, and report analysis.",
        "tags": ["Data analysis", "Problem solving", "Strategic planning"],
    },
    "Application Developer": {
        "description": "Analyze customer needs and design systems and solutions for the cloud.",
        "tags": ["Managing projects", "Learning new technologies", "Problem solving"],
    },
    "Human Resources Specialist": {
        "description": "Recruit and place individuals within an organization and address employee relations matters.",
        "tags": ["Working with people", "Communication", "Problem solving"],
    },
    "Data Engineer": {
        "description": "Design and build systems to collect and transform data into usable information for data science.",
        "tags": ["Working with numbers", "Identifying patterns", "Problem solving"],
    },
    "Back-End Developer": {
        "description": "Build the structures that help websites function using industry-standard tools and systems.",
        "tags": ["Analytical thinking", "Problem solving", "Collaboration"],
    },
    "Full Stack Developer": {
        "description": "Create front-end and back-end components of applications and manage them through the software lifecycle.",
        "tags": ["User experience", "Technology", "Problem solving"],
    },
    "DevOps Engineer": {
        "description": "Build the tools and infrastructure that let companies maintain and improve their platform.",
        "tags": ["Building tools", "Problem solving", "Collaboration"],
    },
    "Payroll Specialist": {
        "description": "Manage payroll processing, compliance, and tax reporting with strong data management and problem-solving skills.",
        "tags": ["Payroll & compensation", "Compliance", "Confidentiality & security", "Troubleshooting"],
    },
    "Compensation Analyst": {
        "description": "Use strategic thinking, collaboration, and data analysis to shape fair, competitive compensation programs.",
        "tags": ["Payroll & compensation", "Market research", "Data analysis", "Compliance", "Reporting"],
    },
    "Cloud Support Associate": {
        "description": "Manage and support end-user cloud technologies, ensuring system health and resolving issues.",
        "tags": ["Attention to detail", "Automation", "Technical challenges"],
    },
    "Technology Consultant": {
        "description": "Provide clients with strategic guidance on using technology to meet business objectives.",
        "tags": ["Strategic planning", "Improving processes", "Technology"],
    },
    "Sales Operations Specialist": {
        "description": "Create strategies that support sales teams to optimize growth.",
        "tags": ["Leadership", "Troubleshooting", "Improving processes"],
    },
    "iOS Developer": {
        "description": "Build and write code for mobile apps on Apple devices like the iPhone and iPad.",
        "tags": ["Creative challenges", "User experience", "Mobile technology"],
    },
    "Marketing Analyst": {
        "description": "Perform research and gather data to help companies market their products or services.",
        "tags": ["Working with numbers", "Understanding people", "Collaboration"],
    },
    "IT Project Manager": {
        "description": "Oversee IT projects, ensuring they're completed within set timeframes and budgets.",
        "tags": ["Leadership", "Problem solving", "Technology"],
    },
    "Android Developer": {
        "description": "Build and write code for mobile apps on Android smartphones and tablets.",
        "tags": ["Creative challenges", "User experience", "Mobile technology"],
    },
    "Sales Development Representative": {
        "description": "Work with prospective customers to help them through their buying journey.",
        "tags": ["Engaging with people", "Building relationships", "Understanding people"],
    },
    "Career Coach": {
        "description": "Help individuals plan their career choices through goal setting and skills development.",
        "tags": ["Helping people", "Communication", "Strategic planning"],
    },
    "Data Warehouse Developer": {
        "description": "Design and build systems to collect, transform, and store data for Business Intelligence.",
        "tags": ["Building tools", "Identifying patterns", "Problem solving"],
    },
    "Network Engineer": {
        "description": "Monitor, troubleshoot, and maintain networks in a 24/7 environment to ensure stability and security.",
        "tags": ["Technology", "Problem solving", "Analytical thinking"],
    },
    "Customer Service Representative": {
        "description": "Troubleshoot, communicate, and maintain records to provide quality service.",
        "tags": ["Helping people", "Problem solving", "Communication"],
    },
    "Solutions Architect": {
        "description": "Work closely with clients to implement and support solutions and ensure customer success.",
        "tags": ["Technology", "Problem solving", "Collaboration"],
    },
    "Real Estate Agent": {
        "description": "Facilitate property transactions by listing properties, negotiating deals, and guiding clients.",
        "tags": ["Entrepreneurship", "Working with people", "Architecture & property"],
    },
    "Sales Representative": {
        "description": "Analyze sales activity to advise on ways to increase sales.",
        "tags": ["Engaging with people", "Building relationships", "Understanding people"],
    },
    "Recruiter": {
        "description": "Identify, attract, and hire qualified candidates by managing the end-to-end hiring process.",
        "tags": ["Working with people", "Building relationships", "Attention to detail"],
    },
    "Systems Analyst": {
        "description": "Evaluate and improve IT systems by translating business needs into effective technical solutions.",
        "tags": ["Problem solving", "Technology", "Collaboration"],
    },
    "Health Coach": {
        "description": "Guide individuals in making sustainable lifestyle changes to improve their overall health and well-being.",
        "tags": ["Health & fitness", "Teaching & coaching", "Communication"],
    },
}
 
# ---------- QUESTIONS ----------
# Each option scores one or more canonical tags. Weight 2 = primary fit,
# weight 1 = secondary fit.
QUESTIONS = [
    {
        "prompt": "Which of these tasks would you enjoy the most?",
        "options": {
            "A": "Fixing a bug in a computer program",
            "B": "Turning messy data into a simple chart",
            "C": "Sketching a new logo or app design",
            "D": "Helping two friends solve an argument",
        },
        "scores": {
            "A": {"Problem solving": 2, "Writing code": 1},
            "B": {"Data analysis": 2, "Identifying patterns": 1},
            "C": {"Art & visual design": 2, "Creativity": 1},
            "D": {"Working with people": 2, "Communication": 1},
        },
    },
    {
        "prompt": "A friend needs your help. What would you do?",
        "options": {
            "A": "Fix their laptop or phone problem",
            "B": "Help them organize their money",
            "C": "Help them feel motivated to exercise",
            "D": "Introduce them to people who could help",
        },
        "scores": {
            "A": {"Troubleshooting": 2, "Technical challenges": 1},
            "B": {"Attention to detail": 2, "Organization & planning": 1},
            "C": {"Health & fitness": 2, "Teaching & coaching": 1},
            "D": {"Networking": 2, "Building relationships": 1},
        },
    },
    {
        "prompt": "What kind of story do you like telling?",
        "options": {
            "A": "A story with pictures or video",
            "B": "A story you write, like a blog post",
            "C": "A story using numbers and facts",
            "D": "A story about people and friendship",
        },
        "scores": {
            "A": {"Visual communication": 2, "Creativity": 1},
            "B": {"Storytelling": 2, "Communication": 1},
            "C": {"Data analysis": 2, "Reporting": 1},
            "D": {"Building relationships": 2, "Networking": 1},
        },
    },
    {
        "prompt": "Pick an extra task you would enjoy.",
        "options": {
            "A": "Make a boring, repeated task easier",
            "B": "Learn a new app or technology",
            "C": "Improve something that does not work well",
            "D": "Help a teammate learn something new",
        },
        "scores": {
            "A": {"Automation": 2, "Building tools": 1},
            "B": {"Learning new technologies": 2, "Intellectual curiosity": 1},
            "C": {"Improving processes": 2, "Strategic planning": 1},
            "D": {"Teaching & coaching": 2, "Helping people": 1},
        },
    },
    {
        "prompt": "Which place would you like to work in one day?",
        "options": {
            "A": "A hospital, helping it run well",
            "B": "Helping people buy or sell homes",
            "C": "A team that keeps information safe",
            "D": "A team that builds computer systems online",
        },
        "scores": {
            "A": {"Healthcare": 2, "Managing operations": 1},
            "B": {"Architecture & property": 2, "Entrepreneurship": 1},
            "C": {"Confidentiality & security": 2, "Compliance": 1},
            "D": {"Technology": 2, "Automation": 1},
        },
    },
    {
        "prompt": "What makes you feel good?",
        "options": {
            "A": "Making sure every number is correct",
            "B": "Finding a new, creative solution",
            "C": "Helping someone feel better",
            "D": "Watching a plan finish on time",
        },
        "scores": {
            "A": {"Attention to detail": 2, "Working with numbers": 1},
            "B": {"Creativity": 2, "Problem solving": 1},
            "C": {"Helping people": 2, "Understanding people": 1},
            "D": {"Organization & planning": 2, "Managing projects": 1},
        },
    },
    {
        "prompt": "If you helped build a phone app, which task would you like?",
        "options": {
            "A": "Designing the screens people touch",
            "B": "Writing the code that runs the app",
            "C": "Testing the app and fixing bugs",
            "D": "Getting more people to use it",
        },
        "scores": {
            "A": {"User experience": 2, "Creative challenges": 1},
            "B": {"Mobile technology": 2, "Writing code": 1},
            "C": {"Technical challenges": 2, "Troubleshooting": 1},
            "D": {"Engaging with people": 2, "Following trends": 1},
        },
    },
    {
        "prompt": "In a group project, what role do you usually take?",
        "options": {
            "A": "The builder: makes the solution",
            "B": "The analyst: looks at information and explains it",
            "C": "The connector: helps everyone work well together",
            "D": "The leader: decides what to do and leads the team",
        },
        "scores": {
            "A": {"Writing code": 2, "Building tools": 1},
            "B": {"Data analysis": 2, "Analytical thinking": 1},
            "C": {"Collaboration": 2, "Building relationships": 1},
            "D": {"Leadership": 2, "Strategic planning": 1},
        },
    },
    {
        "prompt": "You help run your school club's money and information. Which task would you enjoy most?",
        "options": {
            "A": "Making sure everyone gets their money on time",
            "B": "Looking at prices and planning how to spend money",
            "C": "Organizing daily activities so everything works well",
            "D": "Keeping the club's information correct",
        },
        "scores": {
            "A": {"Payroll & compensation": 2, "Compliance": 1},
            "B": {"Market research": 2, "Working with numbers": 1},
            "C": {"Managing operations": 2, "Administrative work": 1},
            "D": {"Managing data": 2, "Data integrity": 1},
        },
    },
    {
        "prompt": "How do you like to solve problems?",
        "options": {
            "A": "Alone, checking every detail carefully",
            "B": "By looking at data and facts",
            "C": "By working together with a team",
            "D": "By making a plan for the future",
        },
        "scores": {
            "A": {"Attention to detail": 2, "Intellectual curiosity": 1},
            "B": {"Data analysis": 2, "Working with numbers": 1},
            "C": {"Collaboration": 2, "Working with people": 1},
            "D": {"Strategic planning": 2, "Decision making": 1},
        },
    },
]
 
 
def _max_possible_per_tag():
    """Max score each tag could theoretically earn if every question's
    highest-weighted option for that tag were picked."""
    max_scores = {}
    for q in QUESTIONS:
        per_question_best = {}
        for opt_scores in q["scores"].values():
            for tag, pts in opt_scores.items():
                per_question_best[tag] = max(per_question_best.get(tag, 0), pts)
        for tag, pts in per_question_best.items():
            max_scores[tag] = max_scores.get(tag, 0) + pts
    return max_scores
 
 
MAX_TAG_SCORE = _max_possible_per_tag()
 
 
def init_state():
    if "idx" not in st.session_state:
        st.session_state.idx = 0
    if "answers" not in st.session_state:
        st.session_state.answers = [None] * len(QUESTIONS)
    if "done" not in st.session_state:
        st.session_state.done = False
 
 
def score_answers(answers):
    """Sum up tag points across all answered questions."""
    scores = {}
    for i, ans_key in enumerate(answers):
        if ans_key is None:
            continue
        q = QUESTIONS[i]
        for tag, pts in q["scores"].get(ans_key, {}).items():
            scores[tag] = scores.get(tag, 0) + pts
    return scores
 
 
def top_tags(scores, top_k=TOP_N_TAGS):
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return [t for t, v in ranked if v > 0][:top_k]
 
 
def top_recommendations(scores, top_k=TOP_N_RESULTS):
    """Rank roles by how well their tags match the user's scored tags.
 
    Each of a role's tags is normalized against its own max-possible score
    (so a tag reachable via many questions doesn't dominate a tag reachable
    via only one), then averaged across the role's tags. This keeps a
    3-tag role and a 5-tag role on equal footing instead of letting raw
    point totals favor whichever role happens to have more tags or tags
    with a higher ceiling.
    """
    results = []
    for role, info in ROLES.items():
        tags = info["tags"]
        ratios = [
            min(scores.get(t, 0), MAX_TAG_SCORE.get(t, 1)) / MAX_TAG_SCORE.get(t, 1)
            for t in tags
        ]
        pct = round(100 * sum(ratios) / len(ratios)) if ratios else 0
        earned = sum(scores.get(t, 0) for t in tags)
        matched = [t for t in tags if scores.get(t, 0) > 0]
        results.append(
            {
                "role": role,
                "description": info["description"],
                "tags": tags,
                "matched_tags": matched,
                "score": earned,
                "pct": min(pct, 100),
            }
        )
    results.sort(key=lambda r: (r["pct"], r["score"]), reverse=True)
    return results[:top_k]
 
 
def tag_pie_chart(scores):
    """Circle graph (pie chart) of the student's top scored interests."""
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:TOP_N_TAGS]
    labels = [t for t, _ in ranked]
    values = [v for _, v in ranked]
 
    fig = go.Figure(
        go.Pie(
            labels=labels,
            values=values,
            hole=0,
            textinfo="label+percent",
            textposition="outside",
            sort=False,
        )
    )
    fig.update_layout(
        margin=dict(l=10, r=10, t=10, b=10),
        height=420,
        showlegend=False,
    )
    return fig
 
 
# ---------- UI ----------
init_state()
 
st.title("Find Your Coursera Career Match")
st.caption("Answer some easy questions to see which careers fit you best.")
 
progress = st.session_state.idx / len(QUESTIONS)
st.progress(progress)
 
if not st.session_state.done:
    q = QUESTIONS[st.session_state.idx]
    st.subheader(f"Question {st.session_state.idx + 1} of {len(QUESTIONS)}")
 
    labels = [f"{k}) {v}" for k, v in q["options"].items()]
    keys = list(q["options"].keys())
 
    with st.form("quiz_form", clear_on_submit=False):
        picked_label = st.radio(q["prompt"], labels, index=0)
        submitted = st.form_submit_button("Next")
 
    if submitted:
        picked_key = picked_label.split(")")[0].strip()
        if picked_key not in keys:
            picked_key = keys[0]
 
        st.session_state.answers[st.session_state.idx] = picked_key
 
        if st.session_state.idx < len(QUESTIONS) - 1:
            st.session_state.idx += 1
        else:
            st.session_state.done = True
 
        st.rerun()
 
else:
    scores = score_answers(st.session_state.answers)
    recs = top_recommendations(scores, top_k=TOP_N_RESULTS)
 
    st.success("Your result is ready ✅")
 
    st.subheader("Top Recommended Career Tracks")
    for i, r in enumerate(recs, start=1):
        with st.container(border=True):
            st.markdown(f"**{i}. {r['role']}** — {r['pct']}% match")
            st.write(r["description"])
            tag_line = ", ".join(
                f"**{t}**" if t in r["matched_tags"] else t for t in r["tags"]
            )
            st.caption(f"Great if you like: {tag_line}")
 
    st.subheader("Your Top Interests")
    st.plotly_chart(tag_pie_chart(scores), use_container_width=True)
 
    with st.expander("See all interest scores"):
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        st.write({k: v for k, v in ranked})
 
    if st.button("Restart"):
        for k in ["idx", "answers", "done"]:
            st.session_state.pop(k, None)
        st.rerun()
 

