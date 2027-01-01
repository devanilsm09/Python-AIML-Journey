
from pathlib import Path
import streamlit as st

# ---------------- CONFIGURATION ----------------

st.set_page_config(
    page_title="FileFlow | Smart File Manager",
    page_icon="📁",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
FILE_DIR = BASE_DIR / "user_files"
FILE_DIR.mkdir(exist_ok=True)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #0b1020 0%, #17132e 55%, #10182c 100%);
    color: #f5f5ff;
}

/* Main content width */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #17152f, #101629);
    border-right: 1px solid rgba(160, 130, 255, 0.2);
}

section[data-testid="stSidebar"] h1 {
    color: #a78bfa;
    font-weight: 900;
}

/* Hero section */
.hero {
    padding: 35px;
    border-radius: 22px;
    background: linear-gradient(120deg, #37216e, #512da8, #24235b);
    border: 1px solid rgba(255,255,255,0.15);
    box-shadow: 0 12px 35px rgba(100, 70, 220, 0.2);
    margin-bottom: 28px;
    animation: fadeIn 0.8s ease;
}

.hero h1 {
    font-size: 42px;
    font-weight: 900;
    color: white;
    margin-bottom: 8px;
}

.hero p {
    color: #ded8ff;
    font-size: 16px;
    margin-bottom: 0;
}

/* Animated accent */
.gradient-text {
    background: linear-gradient(90deg, #c4b5fd, #67e8f9, #f0abfc);
    background-size: 200% auto;
    color: transparent;
    background-clip: text;
    -webkit-background-clip: text;
    animation: gradientMove 4s linear infinite;
}

@keyframes gradientMove {
    to { background-position: 200% center; }
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(15px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Statistic cards */
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #211c43, #191d38);
    border: 1px solid rgba(167, 139, 250, 0.25);
    padding: 22px;
    border-radius: 18px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.2);
    transition: all 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    border-color: #a78bfa;
    box-shadow: 0 10px 25px rgba(124, 91, 230, 0.2);
}

div[data-testid="stMetricLabel"] {
    color: #c4b5fd;
}

div[data-testid="stMetricValue"] {
    color: #ffffff;
    font-weight: 800;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button {
    border-radius: 11px;
    border: 1px solid #8b5cf6;
    font-weight: 700;
    transition: all 0.25s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    transform: translateY(-3px);
    box-shadow: 0 6px 18px rgba(139, 92, 246, 0.35);
    border-color: #c4b5fd;
}

/* Inputs */
.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
}

/* File cards */
.file-card {
    padding: 18px;
    margin-bottom: 12px;
    border-radius: 15px;
    background: linear-gradient(120deg, #211d42, #19233c);
    border: 1px solid rgba(167, 139, 250, 0.2);
    transition: all 0.3s ease;
}

.file-card:hover {
    transform: translateX(5px);
    border-color: #a78bfa;
    background: #28234e;
}

/* Section headings */
.section-heading {
    font-size: 25px;
    font-weight: 800;
    color: #c4b5fd;
    margin-top: 15px;
    margin-bottom: 18px;
}

/* Small labels */
.small-label {
    color: #a5b4fc;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 1px;
}

/* Footer */
.footer {
    text-align: center;
    padding: 25px 10px;
    color: #9ca3af;
    font-size: 13px;
    border-top: 1px solid rgba(167, 139, 250, 0.2);
    margin-top: 35px;
}

.footer strong {
    color: #c4b5fd;
}

/* Hide default Streamlit menu */
#MainMenu {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HELPER FUNCTIONS ----------------

def get_file_path(filename):
    if not filename or Path(filename).name != filename:
        raise ValueError("Please enter a valid file name.")

    return FILE_DIR / filename


def get_files():
    return sorted(
        [p for p in FILE_DIR.iterdir() if p.is_file()]
    )


# ---------------- SIDEBAR ----------------

st.sidebar.markdown("""
<h1>📁 FileFlow</h1>
<p style="color:#aaa5c9;">
Your files. Your control.
</p>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.markdown(
    '<p class="small-label">MAIN MENU</p>',
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "➕ Create File",
        "📖 Read File",
        "✏️ Update File",
        "🗑️ Delete File"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown("""
<div style="padding:12px; background:#211d42; border-radius:12px;">
    <p style="color:#c4b5fd; font-weight:700;">
        ✨ FileFlow Pro
    </p>
    <p style="font-size:12px; color:#aaa5c9;">
        Organize your digital workspace with ease.
    </p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown(
    """
    <br>
    <p style="font-size:12px;color:#888;">
    ⚡ Powered by Python & Streamlit
    </p>
    """,
    unsafe_allow_html=True
)


# ---------------- HERO HEADER ----------------

st.markdown("""
<div class="hero">
    <div class="small-label">WELCOME TO YOUR DIGITAL WORKSPACE</div>
    <h1>Manage Files <span class="gradient-text">Smarter.</span></h1>
    <p>
        Create, organize, update and manage your files
        from one simple and powerful dashboard.
    </p>
    <br>
    <p style="font-size:13px; color:#ddd6fe;">
        ✦ ORGANIZE &nbsp; • &nbsp; CREATE &nbsp; • &nbsp;
        MANAGE &nbsp; • &nbsp; SIMPLIFY
    </p>
</div>
""", unsafe_allow_html=True)

files = get_files()


# ---------------- DASHBOARD ----------------

if page == "🏠 Dashboard":

    st.markdown(
        '<div class="section-heading">📊 Dashboard Overview</div>',
        unsafe_allow_html=True
    )

    total_size = sum(f.stat().st_size for f in files)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "📁 Total Files",
        len(files)
    )

    col2.metric(
        "💾 Total Storage",
        f"{total_size / 1024:.2f} KB"
    )

    col3.metric(
        "📂 Storage Location",
        "user_files"
    )

    st.divider()

    st.markdown(
        '<div class="section-heading">📂 Your Files</div>',
        unsafe_allow_html=True
    )

    if files:
        for file in files:

            size = file.stat().st_size

            st.markdown(f"""
            <div class="file-card">
                <div style="display:flex;justify-content:space-between;
                            align-items:center;flex-wrap:wrap;">
                    <div>
                        <span style="font-size:23px;">📄</span>
                        <span style="font-size:16px;font-weight:700;
                                     color:#ffffff;">
                            {file.name}
                        </span>
                    </div>
                    <span style="color:#c4b5fd;font-size:13px;">
                        {size} bytes
                    </span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    else:
        st.info("Your workspace is empty. Create your first file!")


# ---------------- CREATE FILE ----------------

elif page == "➕ Create File":

    st.markdown(
        '<div class="section-heading">✨ Create Something New</div>',
        unsafe_allow_html=True
    )

    st.write("Add a new file to your personal workspace.")

    with st.form("create_form"):

        filename = st.text_input(
            "📄 File Name",
            placeholder="example.txt"
        )

        content = st.text_area(
            "✍️ Write Your Content",
            height=200,
            placeholder="Start writing your content here..."
        )

        submitted = st.form_submit_button(
            "🚀 Create File",
            type="primary"
        )

    if submitted:
        try:
            path = get_file_path(filename)

            if path.exists():
                st.error("A file with this name already exists.")

            else:
                path.write_text(content, encoding="utf-8")
                st.success(f"🎉 Successfully created {filename}!")
                st.balloons()

        except Exception as err:
            st.error(f"Error: {err}")


# ---------------- READ FILE ----------------

elif page == "📖 Read File":

    st.markdown(
        '<div class="section-heading">📖 Explore Your Files</div>',
        unsafe_allow_html=True
    )

    st.write("Select a file and view its content.")

    if files:

        selected = st.selectbox(
            "Choose Your File",
            [f.name for f in files]
        )

        if st.button("👁️ Open File", type="primary"):

            try:
                content = get_file_path(selected).read_text(
                    encoding="utf-8"
                )

                st.success("File opened successfully!")

                st.text_area(
                    "📄 File Content",
                    value=content,
                    height=280
                )

            except Exception as err:
                st.error(f"Error: {err}")

    else:
        st.info("No files available. Create a file first.")


# ---------------- UPDATE FILE ----------------

elif page == "✏️ Update File":

    st.markdown(
        '<div class="section-heading">✏️ Update Your Files</div>',
        unsafe_allow_html=True
    )

    st.write("Modify your existing files whenever you need.")

    if files:

        selected = st.selectbox(
            "Select a File",
            [f.name for f in files]
        )

        operation = st.radio(
            "Choose Your Action",
            [
                "Append Content",
                "Overwrite Content",
                "Rename File"
            ],
            horizontal=True
        )

        if operation == "Rename File":

            new_name = st.text_input(
                "Enter New File Name",
                placeholder="new_name.txt"
            )

            if st.button("✏️ Rename File", type="primary"):

                try:
                    old_path = get_file_path(selected)
                    new_path = get_file_path(new_name)

                    if new_path.exists():
                        st.error("A file with this name already exists.")

                    else:
                        old_path.rename(new_path)
                        st.success("File renamed successfully!")
                        st.rerun()

                except Exception as err:
                    st.error(f"Error: {err}")

        else:

            new_content = st.text_area(
                "Enter Your Content",
                height=200,
                placeholder="Write the content you want to save..."
            )

            if st.button("💾 Save Changes", type="primary"):

                try:
                    path = get_file_path(selected)

                    if operation == "Append Content":

                        with path.open("a", encoding="utf-8") as f:

                            if path.stat().st_size > 0 and new_content:
                                f.write("\n")

                            f.write(new_content)

                        st.success("Content appended successfully!")

                    else:

                        path.write_text(
                            new_content,
                            encoding="utf-8"
                        )

                        st.success("File overwritten successfully!")

                except Exception as err:
                    st.error(f"Error: {err}")

    else:
        st.info("No files available to update.")


# ---------------- DELETE FILE ----------------

elif page == "🗑️ Delete File":

    st.markdown(
        '<div class="section-heading">🗑️ Manage Your Storage</div>',
        unsafe_allow_html=True
    )

    st.write("Remove files that you no longer need.")

    if files:

        selected = st.selectbox(
            "Select a File to Delete",
            [f.name for f in files]
        )

        confirm = st.checkbox(
            "I understand and confirm that I want to delete this file."
        )

        if st.button(
            "🗑️ Delete File",
            type="primary",
            disabled=not confirm
        ):

            try:
                get_file_path(selected).unlink()
                st.success("File deleted successfully!")
                st.rerun()

            except Exception as err:
                st.error(f"Error: {err}")

    else:
        st.info("No files available to delete.")


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    <p>
        <strong>📁 FileFlow</strong>
    </p>
    <p>
        Your digital workspace, organized beautifully.
    </p>
    <p>
        Built with ❤️ using Python & Streamlit
    </p>
    <p style="font-size:11px;">
        © 2027 FileFlow | All Rights Reserved
    </p>
</div>
""", unsafe_allow_html=True)
