
from pathlib import Path
import streamlit as st
import html

# ==================================================
# 1. CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="FileFlow | Smart File Manager",
    page_icon="📁",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent
FILE_DIR = BASE_DIR / "user_files"
FILE_DIR.mkdir(exist_ok=True)


# ==================================================
# 2. CUSTOM CSS
# ==================================================

st.markdown("""
<style>

/* GLOBAL BACKGROUND */

.stApp {
    background: linear-gradient(
        135deg,
        #0b1020,
        #17132e,
        #10182c
    );
    color: #f5f3ff;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* GENERAL TEXT */

.stApp p {
    color: #e5e7eb;
    font-size: 16px;
    line-height: 1.7;
}

/* STREAMLIT MESSAGE BOXES: ERROR, WARNING, SUCCESS AND INFO */

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] {
    color: #1f2937 !important;
    font-weight: 650 !important;
}

.stApp label {
    color: #eee9ff !important;
    font-size: 15px !important;
    font-weight: 600 !important;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #17152f,
        #101629
    ) !important;
    border-right: 1px solid #40336d;
}

section[data-testid="stSidebar"] h1 {
    color: #c4b5fd !important;
    font-size: 30px !important;
    font-weight: 900 !important;
}

section[data-testid="stSidebar"] p {
    color: #ded8ff !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    padding: 8px;
    border-radius: 10px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label p {
    color: #ffffff !important;
    font-size: 16px !important;
    font-weight: 650 !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(139, 92, 246, 0.2);
}

/* HERO BANNER */

.hero {
    padding: 42px;
    border-radius: 24px;

    background: linear-gradient(
        120deg,
        #37216e,
        #512da8,
        #24235b
    );

    border: 1px solid rgba(255,255,255,0.2);

    box-shadow: 0 15px 40px rgba(100,70,220,0.22);

    margin-bottom: 32px;

    animation: fadeIn 0.8s ease;
}

.hero h1 {
    font-size: clamp(34px, 4vw, 50px);
    font-weight: 900;
    color: #ffffff;
    line-height: 1.2;
    margin: 14px 0;
}

.hero p {
    color: #eee9ff;
    font-size: 18px;
    line-height: 1.7;
}

.hero-tag {
    color: #ddd6fe;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 2px;
}

/* GRADIENT TEXT */

.gradient-text {
    background: linear-gradient(
        90deg,
        #c4b5fd,
        #67e8f9,
        #f0abfc,
        #c4b5fd
    );

    background-size: 300% auto;
    color: transparent;
    background-clip: text;
    -webkit-background-clip: text;

    animation: gradientMove 5s linear infinite;
}

@keyframes gradientMove {
    to {
        background-position: 300% center;
    }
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

/* SECTION HEADINGS */

.section-heading {
    font-size: 29px;
    font-weight: 850;
    color: #d5c8ff;
    margin: 18px 0 22px;
}

/* DASHBOARD METRICS */

div[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        #25204b,
        #191d38
    ) !important;

    border: 1px solid #51447e;
    padding: 24px;
    border-radius: 18px;

    box-shadow: 0 8px 22px rgba(0,0,0,0.2);

    transition: all 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    border-color: #c4b5fd;
    box-shadow: 0 12px 28px rgba(139,92,246,0.25);
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p {
    color: #d5c8ff !important;
    font-size: 15px !important;
    font-weight: 700 !important;
}

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] div {
    color: #ffffff !important;
    font-size: 27px !important;
    font-weight: 900 !important;
}

/* BUTTONS */

.stButton button,
.stFormSubmitButton button {
    min-height: 45px;
    border-radius: 12px;
    font-size: 16px !important;
    font-weight: 750 !important;
    border: 1px solid #9b7aff;
    transition: all 0.25s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    transform: translateY(-3px);
    box-shadow: 0 7px 20px rgba(139,92,246,0.35);
    border-color: #ddd6fe;
}

/* INPUT FIELDS */

.stTextInput input,
.stTextArea textarea {
    background: #211d42 !important;
    color: #ffffff !important;
    border: 1px solid #65548f !important;
    border-radius: 11px !important;
    font-size: 16px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #aaa5c9 !important;
}

/* SELECT BOX */

.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #ffffff !important;
    font-size: 15px !important;
}

/* RADIO AND CHECKBOX */

.stRadio label p,
.stCheckbox label p {
    color: #eee9ff !important;
    font-size: 15px !important;
}

/* FILE CARDS */

.file-card {
    padding: 20px;
    margin-bottom: 14px;
    border-radius: 16px;

    background: linear-gradient(
        120deg,
        #25204b,
        #19233c
    );

    border: 1px solid #51447e;
    transition: all 0.3s ease;
}

.file-card:hover {
    transform: translateX(5px);
    border-color: #bba6ff;
    background: #2b2552;
}

.file-name {
    color: #ffffff;
    font-size: 17px;
    font-weight: 750;
}

.file-size {
    color: #c4b5fd;
    font-size: 14px;
    font-weight: 600;
}

/* FOOTER */

.footer {
    text-align: center;
    padding: 30px 10px;
    border-top: 1px solid #40336d;
    margin-top: 40px;
}

.footer p {
    color: #c4b5fd;
    font-size: 14px;
}

.footer strong {
    color: #ffffff;
    font-size: 21px;
}

/* TOP HEADER */

header[data-testid="stHeader"] {
    background: transparent !important;
}

/* DIVIDERS */

hr {
    border-color: #40336d !important;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. HELPER FUNCTIONS
# ==================================================

def get_file_path(filename):

    if not filename or not filename.strip():
        raise ValueError("File name cannot be empty.")

    if Path(filename).name != filename or filename in (".", ".."):
        raise ValueError("Please enter a valid file name.")

    return FILE_DIR / filename


def get_files():

    return sorted(
        [file for file in FILE_DIR.iterdir() if file.is_file()],
        key=lambda file: file.name.lower()
    )


# ==================================================
# 4. SIDEBAR
# ==================================================

st.sidebar.markdown("""
<h1>📁 FileFlow</h1>
<p>Your files. Your control.</p>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.markdown("""
<p style="
    color:#c4b5fd;
    font-size:13px;
    font-weight:800;
    letter-spacing:1.5px;
">
MAIN MENU
</p>
""", unsafe_allow_html=True)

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

st.sidebar.html("""
<div style="
    padding:18px;
    background:linear-gradient(135deg,#29204f,#211d42);
    border:1px solid #51447e;
    border-radius:15px;
">
    <p style="color:#ddd6fe;font-size:17px;font-weight:800;">
        ✨ FileFlow Pro
    </p>

    <p style="font-size:14px;color:#e5dcff;">
        Organize your digital workspace with ease.
    </p>
</div>
""")

st.sidebar.markdown("""
<p style="font-size:13px;color:#c4b5fd;">
⚡ Powered by Python & Streamlit
</p>
""", unsafe_allow_html=True)


# ==================================================
# 5. HERO HEADER
# ==================================================

st.html("""
<div class="hero">

    <div class="hero-tag">
        WELCOME TO YOUR DIGITAL WORKSPACE
    </div>

    <h1>
        Manage Files
        <span class="gradient-text">Smarter.</span>
    </h1>

    <p>
        Create, organize, update and manage your files
        from one simple and powerful dashboard.
    </p>

    <br>

    <div class="hero-tag">
        ✦ ORGANIZE &nbsp; • &nbsp; CREATE &nbsp; • &nbsp;
        MANAGE &nbsp; • &nbsp; SIMPLIFY
    </div>

</div>
""")


# ==================================================
# 6. GET FILES
# ==================================================

files = get_files()


# ==================================================
# 7. DASHBOARD
# ==================================================

if page == "🏠 Dashboard":

    st.html("""
    <div class="section-heading">
        📊 Dashboard Overview
    </div>
    """)

    total_size = sum(file.stat().st_size for file in files)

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

    st.html("""
    <div class="section-heading">
        📂 Your Files
    </div>
    """)

    if files:

        for file in files:

            safe_name = html.escape(file.name)
            size = file.stat().st_size

            st.html(f"""
            <div class="file-card">

                <div style="
                    display:flex;
                    justify-content:space-between;
                    align-items:center;
                    flex-wrap:wrap;
                    gap:10px;
                ">

                    <div>
                        <span style="font-size:25px;">📄</span>

                        <span class="file-name">
                            {safe_name}
                        </span>
                    </div>

                    <span class="file-size">
                        {size} bytes
                    </span>

                </div>

            </div>
            """)

    else:

        st.info(
            "Your workspace is empty. Create your first file!"
        )


# ==================================================
# 8. CREATE FILE
# ==================================================

elif page == "➕ Create File":

    st.html("""
    <div class="section-heading">
        ✨ Create Something New
    </div>
    """)

    st.write(
        "Add a new file to your personal workspace."
    )

    with st.form("create_form"):

        filename = st.text_input(
            "📄 File Name",
            placeholder="example.txt"
        )

        content = st.text_area(
            "✍️ Write Your Content",
            height=220,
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

                st.error(
                    "A file with this name already exists."
                )

            else:

                path.write_text(
                    content,
                    encoding="utf-8"
                )

                st.success(
                    f"Successfully created {filename}!"
                )

                st.balloons()

        except (ValueError, OSError) as err:

            st.error(f"Error: {err}")


# ==================================================
# 9. READ FILE
# ==================================================

elif page == "📖 Read File":

    st.html("""
    <div class="section-heading">
        📖 Explore Your Files
    </div>
    """)

    st.write(
        "Select a file and view its content."
    )

    if files:

        selected = st.selectbox(
            "Choose Your File",
            [file.name for file in files]
        )

        if st.button(
            "👁️ Open File",
            type="primary"
        ):

            try:

                content = get_file_path(selected).read_text(
                    encoding="utf-8"
                )

                st.success(
                    "File opened successfully!"
                )

                st.text_area(
                    "📄 File Content",
                    value=content,
                    height=300
                )

            except (ValueError, OSError) as err:

                st.error(f"Error: {err}")

    else:

        st.info(
            "No files available. Create a file first."
        )


# ==================================================
# 10. UPDATE FILE
# ==================================================

elif page == "✏️ Update File":

    st.html("""
    <div class="section-heading">
        ✏️ Update Your Files
    </div>
    """)

    st.write(
        "Modify your existing files whenever you need."
    )

    if files:

        selected = st.selectbox(
            "Select a File",
            [file.name for file in files]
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

            if st.button(
                "✏️ Rename File",
                type="primary"
            ):

                try:

                    old_path = get_file_path(selected)
                    new_path = get_file_path(new_name)

                    if new_path == old_path:

                        st.warning(
                            "The new name is the same as the old name."
                        )

                    elif new_path.exists():

                        st.error(
                            "A file with this name already exists."
                        )

                    else:

                        old_path.rename(new_path)

                        st.success(
                            "File renamed successfully!"
                        )

                        st.rerun()

                except (ValueError, OSError) as err:

                    st.error(f"Error: {err}")

        else:

            new_content = st.text_area(
                "Enter Your Content",
                height=220,
                placeholder="Write the content you want to save..."
            )

            if st.button(
                "💾 Save Changes",
                type="primary"
            ):

                try:

                    path = get_file_path(selected)

                    if operation == "Append Content":

                        if not new_content:

                            st.warning(
                                "Please enter some content first."
                            )

                        else:

                            with path.open(
                                "a",
                                encoding="utf-8"
                            ) as file:

                                if path.stat().st_size > 0:
                                    file.write("\n")

                                file.write(new_content)

                            st.success(
                                "Content appended successfully!"
                            )

                    else:

                        path.write_text(
                            new_content,
                            encoding="utf-8"
                        )

                        st.success(
                            "File overwritten successfully!"
                        )

                except (ValueError, OSError) as err:

                    st.error(f"Error: {err}")

    else:

        st.info(
            "No files available to update."
        )


# ==================================================
# 11. DELETE FILE
# ==================================================

elif page == "🗑️ Delete File":

    st.html("""
    <div class="section-heading">
        🗑️ Manage Your Storage
    </div>
    """)

    st.write(
        "Remove files that you no longer need."
    )

    if files:

        selected = st.selectbox(
            "Select a File to Delete",
            [file.name for file in files]
        )

        confirm = st.checkbox(
            "I confirm that I want to delete this file."
        )

        if st.button(
            "🗑️ Delete File",
            type="primary",
            disabled=not confirm
        ):

            try:

                get_file_path(selected).unlink()

                st.success(
                    "File deleted successfully!"
                )

                st.rerun()

            except (ValueError, OSError) as err:

                st.error(f"Error: {err}")

    else:

        st.info(
            "No files available to delete."
        )


# ==================================================
# 12. FOOTER
# ==================================================

st.html("""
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

    <p style="font-size:12px;">
        © 2027 FileFlow | All Rights Reserved
    </p>

</div>
""")
