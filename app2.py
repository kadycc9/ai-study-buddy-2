import streamlit as st
from datetime import date

import json
import os
import hashlib

DATA_FILE = "study_buddy_data.json"

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def load_data() -> dict:
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                 return json.load(f)
        except Exception:
            return {"users": {}}
    return {"users": {}}

def save_data(data: dict):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4, default=str)

db = load_data()

# إعداد الصفحة
st.set_page_config(
    page_title="Study Buddy",
    page_icon="💜",
    layout="wide",
    initial_sidebar_state="collapsed"
)
if "current_user" not in st.session_state:
    st.session_state.current_user = None

# تصميم التطبيق مع حركة الترحيب وتنسيق الصفحات
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif !important;
    direction: rtl;
    text-align: right;
}

.stApp {
    background: linear-gradient(135deg, #F5F3FF 0%, #EDE9FE 100%);
}

/* حركة الترحيب من اليمين إلى اليسار */
@keyframes slideRightToLeft {
    0% {
       transform: translateX(100vw);
       opacity: 0;
    }
    100% {
         transform: translateX(0);
        opacity: 1;
    }
}

.welcome-container {
    text-align: center;
    padding: 80px 20px 30px 20px;
    overflow: hidden;
}

.welcome-text {
    font-size: 3.5rem;
    font-weight: 800;
    color: #4C1D95;
    animation: slideRightToLeft 1.5s ease-out forwards;
    direction: ltr !important;
    text-align: center !important;
    margin-bottom: 15px;
}

.welcome-sub {
    font-size: 1.3rem;
    color: #6D28D9;
    text-align: center !important;
    margin-bottom: 40px;
}

/* تنسيق الأزرار */
.stButton > button {
    background: linear-gradient(90deg, #7C3AED 0%, #6D28D9 100%);
    color: #FFFFFF !important;
    border: none;
    border-radius: 14px;
    padding: 0.7rem 1.5rem;
    font-weight: 700;
    font-size: 1.05rem;
    transition: all 0.3s ease;
    width: 100%;
    box-shadow: 0 4px 12px rgba(109, 40, 217, 0.2);
}

.stButton > button:hover {
    background: linear-gradient(90deg, #6D28D9 0%, #5B21B6 100%);
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(109, 40, 217, 0.35);
}

.stButton > button p {
    color: #FFFFFF !important;
}

/* بطاقات القوائم الرئيسية */
.menu-card {
    background-color: #FFFFFF;
    padding: 25px;
    border-radius: 18px;
    box-shadow: 0 4px 15px rgba(124, 58, 237, 0.1);
    text-align: center;
    border-top: 5px solid #7C3AED;
    margin-bottom: 10px;
}

.menu-card h3 {
    color: #4C1D95 !important;
    text-align: center !important;
    margin-bottom: 10px;
}

.menu-card p {
    color: #6B7280 !important;
    text-align: center !important;
    font-size: 0.95rem;
}

.subject-item {
    background-color: #FFFFFF;
    padding: 12px 18px;
    border-radius: 12px;
    margin-bottom: 8px;
    font-weight: 600;
    color: #5B21B6;
    border-right: 4px solid #7C3AED;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
* خلفية دراسية فاتحة ومريحة للعين */
.stApp {
    background: linear-gradient(135deg, #F8FAFC 0%, #F3E8FF 50%, #EDE9FE 100%) !important;
    color: #0F172A !important;
}

/* لون الخط أسود واضح وفخم */
h1, h2, h3, h4, p, label, span, div {
    color: #111827 !important;
}

/* الأزرار باللون البنفسجي الفخم */
.stButton > button {
    background: linear-gradient(135deg, #7C3AED 0%, #6D28D9 100%) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 0.65rem 1.4rem !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    box-shadow: 0 6px 16px rgba(124, 58, 237, 0.28) !important;
    transition: all 0.25s ease !important;
    width: 100%;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #6D28D9 0%, #5B21B6 100%) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 10px 22px rgba(109, 40, 217, 0.38) !important;
}

.stButton > button p, .stButton > button span {
    color: #FFFFFF !important;
}

/* تصميم البطاقات الزجاجية الفخمة */
.menu-card {
    background: rgba(255, 255, 255, 0.85) !important;
    backdrop-filter: blur(10px);
    border: 1px solid #DDD6FE !important;
    border-top: 5px solid #7C3AED !important;
    border-radius: 20px !important;
    box-shadow: 0 10px 25px rgba(124, 58, 237, 0.08) !important;
}

/* عناصر المواد والمهام */
.subject-item {
    background: #FFFFFF !important;
    color: #111827 !important;
    border-right: 5px solid #7C3AED !important;
    border-radius: 12px !important;
    box-shadow: 0 4px 12px rgba(124, 58, 237, 0.07) !important;
}
/* نقل القائمة الجانبية إلى اليمين وجعلها عمودية مرتبة */
[data-testid="stSidebar"] {
    right: 0 !important;
    left: auto !important;
    border-left: 2px solid #DDD6FE !important;
    border-right: none !important;
    background: rgba(255, 255, 255, 0.92) !important;
    box-shadow: -4px 0 20px rgba(124, 58, 237, 0.08) !important;
}

/* تحريك زر فتح وإغلاق القائمة لليمين */
[data-testid="stSidebarCollapsedControl"] {
    right: 1rem !important;
    left: auto !important;
}

/* إزاحة المحتوى الرئيسي حتى ما يغطيه الشريط الجانبي */
.stApp {
    direction: rtl;
}
</style>
""", unsafe_allow_html=True)

# تهيئة البيانات والصفحة الحالية
if "page" not in st.session_state:
    st.session_state.page = "welcome"
if "subjects" not in st.session_state:
    st.session_state.subjects = []
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# تهيئة اللغة الافتراضية
if "lang" not in st.session_state:
    st.session_state.lang = "ar"

# قاموس النصوص الكامل للغتين
TEXTS = {
    "ar": {
    "welcome": "أهلاً",
    "menu": "🏠 القائمة الرئيسية",
    "subjects": "📚 المواد الدراسية",
    "tasks": "📝 الواجبات والمهام",
    "progress": "📊 نسبة الإنجاز",
    "logout": "🚪 تسجيل الخروج",
    "menu_title": "📚 القائمة الرئيسية",
    "choose_section": "اختاري القسم الذي تريدين فتحه:",
    "sub_desc": "إضافة وإدارة جميع موادك الدراسية",
    "open_sub": "فتح المواد الدراسية",
    "task_desc": "تسجيل الواجبات وتحديد مواعيد التسليم",
    "open_task": "فتح الواجبات والمهام",
    "prog_desc": "متابعة تقدمك وإحصائيات المهام المكتملة",
    "open_prog": "فتح نسبة الإنجاز",
    "back_menu": "⬅️ رجوع للقائمة الرئيسية",
    "add_sub_btn": "+ إضافة مادة",
    "no_subjects": "لا توجد مواد مضافة بعد.",
    "add_task_btn": "+ إضافة مهمة",
    "task_added": "تمت إضافة المهمة بنجاح!",
    "task_deleted": "تم حذف المهمة!",
    "done": "تم الإنجاز",
    "delete": "حذف",
    "no_tasks": "لا توجد مهام مضافة بعد. يمكنك إضافة مهمة جديدة أعلاه.",
    "progress_title": "📊 نسبة الإنجاز",
    "task_name_label": "اسم المهمة",
    "task_name_placeholder": "مثال: حل تمرين، مشروع، مراجعة...",
    "task_date_label": "موعد التسليم",
    "task_date_placeholder": "اختر تاريخ التسليم",
},
"en": {
    "welcome": "Welcome",
    "menu": "🏠 Main Menu",
    "subjects": "📚 Subjects",
    "tasks": "📝 Tasks & Assignments",
    "progress": "📊 Progress",
    "logout": "🚪 Logout",
    "menu_title": "📚 Main Menu",
    "choose_section": "Choose the section you want to open:",
    "sub_desc": "Add and manage all your study subjects",
    "open_sub": "Open Subjects",
    "task_desc": "Record assignments and set due dates",
    "open_task": "Open Tasks",
    "prog_desc": "Track your progress and completed tasks stats",
    "open_prog": "Open Progress",
    "back_menu": "⬅️ Back to Main Menu",
    "add_sub_btn": "+ Add Subject",
    "no_subjects": "No subjects added yet.",
    "add_task_btn": "+ Add Task",
    "task_added": "Task added successfully!",
    "task_deleted": "Task deleted!",
    "done": "Done",
    "delete": "Delete",
    "no_tasks": "No tasks added yet. Add a new task above.",
    "progress_title": "📊 Progress",
    "task_name_label": "Task Name",
    "task_name_placeholder": "e.g., Solve Exercise, Project, Review...",
    "task_date_label": "Due Date",
    "task_date_placeholder": "Select a due date"
  }
}

t = TEXTS[st.session_state.lang]
direction = "rtl" if st.session_state.lang == "ar" else "ltr"

# تحديث اتجاه الصفحة تلقائياً حسب اللغة
st.markdown(f"""
<style>
.stApp {{
    direction: {direction};
}}
</style>
""", unsafe_allow_html=True)


# --- بوابة الحسابات (تسجيل دخول / حساب جديد) ---
if not st.session_state.current_user:
    st.markdown("<h1 style='text-align:center;'>🔐 Study Buddy Pro</h1>", unsafe_allow_html=True)
    col_l, col_m, col_r = st.columns([1, 1.6, 1])
    with col_m:
        tab_login, tab_reg = st.tabs(["🔑 تسجيل الدخول", "✨ إنشاء حساب"])
        with tab_login:
            u_in = st.text_input("اسم المستخدم (User)", key="l_user")
            p_in = st.text_input("كلمة المرور", type="password", key="l_pass")
            if st.button("دخول"):
                u_key = u_in.strip().lower()
                if u_key in db["users"] and db["users"][u_key]["password"] == hash_password(p_in):
                    st.session_state.current_user = u_key
                    st.session_state.subjects = db["users"][u_key]["subjects"]
                    st.session_state.tasks = db["users"][u_key]["tasks"]
                    st.rerun()
                else:
                    st.error("اليوزر أو الرمز غير صحيح!")
        with tab_reg:
            r_name = st.text_input("الاسم الكامل", key="r_name")
            r_user = st.text_input("اليوزر (إنكليزي)", key="r_user")
            r_pass = st.text_input("الرمز", type="password", key="r_pass")
            if st.button("إنشاء الحساب"):
                u_key = r_user.strip().lower()
                if not r_name.strip() or not u_key or not r_pass.strip():
                    st.warning("املي كل الحقول!")
                elif u_key in db["users"]:
                    st.error("هذا اليوزر موجود مسبقاً!")
                else:
                    db["users"][u_key] = {
                        "name": r_name.strip(),
                        "password": hash_password(r_pass),
                        "subjects": [],
                        "tasks": []
                    }
                    save_data(db)
                    st.session_state.current_user = u_key
                    st.session_state.subjects = []
                    st.session_state.tasks = []
                    st.rerun()
    st.stop()

# حفظ تلقائي لكل تعديل يسويه المستخدم داخل صفحاتك
u_curr = st.session_state.current_user
db["users"][u_curr]["subjects"] = st.session_state.subjects
db["users"][u_curr]["tasks"] = st.session_state.tasks
save_data(db)
with st.sidebar:
    lang_choice = st.radio(
                                                                            "🌐 اللغة / Language",
        options=["ar", "en"],
        format_func=lambda x: "العربية" if x == "ar" else "English",
        index=0 if st.session_state.lang == "ar" else 1,
        horizontal=True,
        key="lang_selector"
    )
    if lang_choice != st.session_state.lang:
        st.session_state.lang = lang_choice
        st.rerun()

    st.markdown(f"### 👋 {t['welcome']} {db['users'][u_curr]['name']}")
    st.markdown("---")
    if st.button(t["menu"], use_container_width=True, key="nav_menu"):
        st.session_state.page = "menu"
        st.rerun()
    if st.button(t["subjects"], use_container_width=True, key="nav_subjects"):
        st.session_state.page = "subjects"
        st.rerun()
    if st.button(t["tasks"], use_container_width=True, key="nav_tasks"):
        st.session_state.page = "tasks"
        st.rerun()
    if st.button(t["progress"], use_container_width=True, key="nav_progress"):
        st.session_state.page = "progress"
        st.rerun()
        st.markdown("---")
    if st.button(t["logout"], use_container_width=True, key="nav_logout"):
        st.session_state.current_user = None
        st.rerun()





# ==========================================
# 1. شاشة الترحيب (Welcome Screen)
# ==========================================
if st.session_state.page == "welcome":
    st.markdown("""
    <div class="welcome-container">
        <div class="welcome-text">Welcome to Study Buddy 💜</div>
        <div class="welcome-sub">رفيقك الذكي لتنظيم الدراسة ومتابعة الإنجاز بكل سهولة</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1.2, 1, 1.2])
    with col2:
         if st.button("Start 🚀", use_container_width=True):
             st.session_state.page = "menu"
             st.rerun()

# ==========================================
# 2. القائمة الرئيسية (Main Menu)
# ==========================================
elif st.session_state.page == "menu":
    st.markdown(f"<h1 style='text-align: center; color: #4C1D95;'>{t['menu_title']}</h1>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align: center; color: #6D28D9; font-size: 1.1rem;'>{t['choose_section']}</p>", unsafe_allow_html=True)
    st.write("")

    c1, c2, c3 = st.columns(3, gap="large")

    with c1:
        st.markdown(f"""
        <div class="menu-card">
            <h1>📚</h1>
            <h3>{t['subjects']}</h3>
            <p>{t['sub_desc']}</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button(t["open_sub"], key="go_subjects"):
            st.session_state.page = "subjects"
            st.rerun()

    with c2:
        st.markdown(f"""
        <div class="menu-card">
            <h1>📝</h1>
            <h3>{t['tasks']}</h3>
            <p>{t['task_desc']}</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button(t["open_task"], key="go_tasks"):
            st.session_state.page = "tasks"
            st.rerun()

    with c3:
        st.markdown(f"""
        <div class="menu-card">
            <h1>📊</h1>
            <h3>{t['progress']}</h3>
            <p>{t['prog_desc']}</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button(t["open_prog"], key="go_progress"):
            st.session_state.page = "progress"
            st.rerun()


# ==========================================
# 3. صفحة المواد الدراسية
# ==========================================
elif st.session_state.page == "subjects":
    if st.button(t["back_menu"]):
        st.session_state.page = "menu"
        st.rerun()

    st.markdown(f"## {t['subjects']}")
    with st.container(border=True):
        label = "اسم المادة الدراسية" if st.session_state.lang == "ar" else "Subject Name"
        placeholder = "مثال: رياضيات، برمجة، فيزياء..." if st.session_state.lang == "ar" else "e.g., Math, Programming, Physics..."
        subject = st.text_input(label, placeholder=placeholder, key="subject_input")
        if st.button(t["add_sub_btn"], key="btn_add_subject"):
            if subject.strip():
               st.session_state.subjects.append(subject.strip())
               msg = "تمت إضافة المادة بنجاح!" if st.session_state.lang == "ar" else "Subject added successfully!"
               st.toast(msg, icon="✅")
               st.rerun()
            else:
               msg = "الرجاء إدخال اسم المادة!" if st.session_state.lang == "ar" else "Please enter a subject name!"
               st.warning(warn)

    st.write("")
    if st.session_state.subjects:
        for i, sub in enumerate(st.session_state.subjects):
            with st.container(border=True):
                c_sub, c_del = st.columns([5, 1])
                with c_sub:
                     st.markdown(f"<div class='subject-item'>📚 {sub}</div>", unsafe_allow_html=True)
                with c_del:
                     if st.button(f"❌ {t['delete']}", key=f"del_sub_{i}"):
                         st.session_state.subjects.pop(i)
                         msg = "تم حذف المادة!" if st.session_state.lang == "ar" else "Subject deleted!"
                         st.toast(msg, icon="🗑️")
                         st.rerun()
    else:
        st.info(t["no_subjects"], icon="ℹ️")


elif st.session_state.page == "tasks":
    if st.button(t["back_menu"]):
        st.session_state.page = "menu"
        st.rerun()
    st.markdown(f"## {t['tasks']}")
    with st.container(border=True):
        label = "اسم المهمة" if st.session_state.lang == "ar" else t["task_name_label"]
        placeholder = "مثال: إكمال التقرير, تحضير العرض..." if st.session_state.lang == "ar" else "e.g., complete report, prepare presentation...]"
        task = st.text_input(label, placeholder=placeholder)
        label_date = "تاريخ المهمة" if st.session_state.lang == "ar" else t["task_date_label"]
        deadline = st.date_input(label_date, value=date.today())
        if st.button(t["add_task_btn"]):
            if task.strip():
                st.session_state.tasks.append({
                    "name": task.strip(),
                    "date": deadline,
                    "done": False
                })
                msg = "تمت إضافة المهمة بنجاح!" if st.session_state.lang == "ar" else "Task added successfully!"
                st.toast(msg, icon="✅")
                st.rerun()
    st.write("")
    if st.session_state.tasks:
        for i, item in enumerate(st.session_state.tasks):
            with st.container(border=True):
                c_task, c_date, c_done, c_del = st.columns([4, 2, 1, 1])
                with c_task:
                    st.markdown(f"<div class='subject-item'>📝 {item['name']}</div>", unsafe_allow_html=True)
                with c_date:
                    st.markdown(f"<div class='subject-item'>📅 {item['date']}</div>", unsafe_allow_html=True)
                with c_done:
                    item["done"] = st.checkbox(t["done"], value=item["done"], key=f"done_{i}")
                with c_del:
                    if st.button(f"❌ {t['delete']}", key=f"del_task_{i}"):
                        st.session_state.tasks.pop(i)
                        msg = t["task_deleted"]
                        st.toast(msg, icon="🗑️")
                        st.rerun()
    else:
        st.info(t["no_tasks"], icon="ℹ️")

elif st.session_state.page == "progress":
    if st.button(t["back_menu"]):
        st.session_state.page = "menu"
        st.rerun()

    st.markdown(f"## {t['progress_title']}")
    total = len(st.session_state.tasks)
    done = sum(item["done"] for item in st.session_state.tasks)
    progress = done / total if total else 0

    with st.container(border=True):
        st.progress(progress)
        st.write("")
    m1, m2, m3 = st.columns(3)
    if st.session_state.lang == "ar":
        m1.metric("عدد المهام المكتملة", f"{done} من أصل {total}")
        m2.metric("نسبة الإنجاز", f"{progress * 100:.0f}%")
        m3.metric("المتبقي", f"{total - done}")
    else:
        m1.metric("Completed Tasks", f"{done} of {total}")
        m2.metric("Progress Rate", f"{progress * 100:.0f}%")
        m3.metric("Remaining", f"{total - done}")

    if total == 0:
        msg = "لا توجد مهام لتقييم نسبة الإنجاز. يرجى إضافة مهام أولاً." if st.session_state.lang == "ar" else "No tasks to evaluate progress. Please add tasks first."
        st.info(msg, icon="ℹ️")
    elif progress == 1:
        msg = "تهانينا! لقد أكملت جميع مهامك بنجاح 🎉" if st.session_state.lang == "ar" else "Congratulations! You completed all your tasks 🎉"
        st.success(msg, icon="🏆")