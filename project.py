import streamlit as st

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Grade Pilot",
    page_icon="🎓",
    layout="centered"
)


# =========================
# STYLE
# =========================

st.markdown("""
<style>

.stApp {

    background: linear-gradient(
        135deg,
        #020617,
        #0B1F3A,
        #123B66,
        #0F766E
    );

}


/* Gradient buttons */

div.stButton > button {

    background: linear-gradient(
        135deg,
        #1D4ED8,
        #0F766E
    );

    color: white;
    border: none;
    border-radius: 12px;
    font-weight: 600;

}


div.stButton > button:hover {

    transform: scale(1.04);
    color: white;

}


/* White cards */

div[data-testid="stVerticalBlockBorderWrapper"] {

    background-color: white !important;

    border-radius: 20px !important;

    padding: 25px !important;

}


div[data-testid="stVerticalBlockBorderWrapper"] * {

    color: #111827 !important;

}


div[data-testid="stVerticalBlockBorderWrapper"] button {

    color: white !important;

}


/* Footer */

.footer {

    border-top: 1px solid #cccccc;

    margin-top: 20px;

    padding-top: 12px;

    text-align: center;

    color: white;

    font-size: 14px;

}

</style>
""", unsafe_allow_html=True)



# =========================
# GPA SCALE
# =========================

GRADE_POINTS = {

    "A": 4.00,
    "A-": 3.67,
    "B+": 3.33,
    "B": 3.00,
    "B-": 2.67,
    "C+": 2.33,
    "C": 2.00,
    "C-": 1.67,
    "D+": 1.33,
    "D": 1.00,
    "F": 0.00

}



# =========================
# SESSION STATE
# =========================

if "page" not in st.session_state:
    st.session_state.page = 1


if "university" not in st.session_state:
    st.session_state.university = "Kuwait University"


if "major" not in st.session_state:
    st.session_state.major = ""


if "total_credits" not in st.session_state:
    st.session_state.total_credits = 120


if "completed_credits" not in st.session_state:
    st.session_state.completed_credits = 0


if "current_gpa" not in st.session_state:
    st.session_state.current_gpa = 0.00


if "num_subjects" not in st.session_state:
    st.session_state.num_subjects = 1



# =========================
# HEADER
# =========================

st.title("🎓 GPA Calculator")

st.caption(
    "Follow these 3 simple steps to calculate your GPA."
)



# =========================
# PAGE 1
# =========================

if st.session_state.page == 1:


    with st.container(border=True):


        st.subheader(
            "🏛️ Select Your University"
        )


        universities = [
            "Kuwait University",
            "AUM",
            "AUK",
            "GUST",
            "KCST",
            "Australian University Kuwait"
        ]


        university = st.selectbox(
            "University",
            universities,
            index=universities.index(st.session_state.university)
            )

        st.session_state.university = university


        empty, button = st.columns([4,1])


        with button:

            if st.button("Next →"):

                st.session_state.page = 2
                st.rerun()



        st.markdown(
            """
            <div class="footer">
            All rights reserved © 2026
            </div>
            """,
            unsafe_allow_html=True
        )



# =========================
# PAGE 2
# =========================

elif st.session_state.page == 2:


    with st.container(border=True):


        st.subheader(
            "📚 Academic Information"
        )


        major = st.text_input(
            "Major",
            value=st.session_state.major
        )


        total_credits = st.number_input(
            "🎓 Total Credits Required to Graduate",
            min_value=1,
            value=st.session_state.total_credits
        )


        completed_credits = st.number_input(
            "✅ Credits Completed So Far",
            min_value=0,
            value=st.session_state.completed_credits
        )


        current_gpa = st.number_input(
            "📈 Current Overall GPA",
            min_value=0.00,
            max_value=4.00,
            value=st.session_state.current_gpa,
            step=0.01
        )


        num_subjects = st.number_input(
            "How many subjects are you taking this semester?",
            min_value=1,
            max_value=18,
            value=st.session_state.num_subjects
        )


        # Save values
        st.session_state.major = major
        st.session_state.total_credits = total_credits
        st.session_state.completed_credits = completed_credits
        st.session_state.current_gpa = current_gpa
        st.session_state.num_subjects = num_subjects


        st.write("")


        empty, buttons = st.columns([3,2])


        with buttons:


            back, next = st.columns(2)


            with back:

                if st.button("← Back"):

                    st.session_state.page = 1
                    st.rerun()



            with next:

                if st.button("Next →"):

                    st.session_state.page = 3
                    st.rerun()



        st.markdown(
            """
            <div class="footer">
            All rights reserved © 2026
            </div>
            """,
            unsafe_allow_html=True
        )



# =========================
# PAGE 3
# =========================

elif st.session_state.page == 3:


    with st.container(border=True):


        st.subheader(
            "📝 Semester Grades"
        )


        total_semester_points = 0

        total_semester_credits = 0



        for i in range(int(st.session_state.num_subjects)):


            st.markdown(
                f"### Subject {i+1}"
            )


            credit = st.number_input(
                f"Credits for Subject {i+1}",
                min_value=1,
                max_value=10,
                value=3,
                key=f"credit_{i}"
            )


            grade = st.selectbox(
                f"Grade for Subject {i+1}",
                list(GRADE_POINTS.keys()),
                key=f"grade_{i}"
            )


            total_semester_points += (
                credit * GRADE_POINTS[grade]
            )


            total_semester_credits += credit



            if i != st.session_state.num_subjects - 1:

                st.divider()



        st.write("")



        empty, buttons = st.columns([3,2])


        with buttons:


            back, calculate_button = st.columns(2)



            with back:

                if st.button("← Back"):

                    st.session_state.page = 2

                    st.rerun()



            with calculate_button:

                calculate = st.button(
                    "Calculate"
                )

        # =========================
        # CALCULATIONS
        # =========================

        if calculate:


            if total_semester_credits > 0:


                term_gpa = (
                    total_semester_points /
                    total_semester_credits
                )


                previous_quality_points = (
                    st.session_state.current_gpa *
                    st.session_state.completed_credits
                )


                semester_quality_points = (
                    term_gpa *
                    total_semester_credits
                )


                new_total_quality_points = (
                    previous_quality_points +
                    semester_quality_points
                )


                new_total_credits = (
                    st.session_state.completed_credits +
                    total_semester_credits
                )


                if new_total_credits > 0:

                    new_overall_gpa = (
                        new_total_quality_points /
                        new_total_credits
                    )

                else:

                    new_overall_gpa = 0



                credits_left = max(
                    0,
                    st.session_state.total_credits -
                    new_total_credits
                )



                graduation_progress = min(
                    100,
                    (
                        new_total_credits /
                        st.session_state.total_credits
                    ) * 100
                )



                st.divider()


                st.subheader(
                    "📊 Results"
                )


                col1, col2 = st.columns(2)



                with col1:

                    st.metric(
                        "📚 Old GPA",
                        f"{st.session_state.current_gpa:.3f}"
                    )


                    st.metric(
                        "🎯 Term GPA",
                        f"{term_gpa:.3f}"
                    )



                with col2:

                    st.metric(
                        "📈 New GPA",
                        f"{new_overall_gpa:.3f}"
                    )


                    st.metric(
                        "🎓 Credits Left",
                        credits_left
                    )



                st.divider()


                st.subheader(
                    "🏁 Graduation Progress"
                )


                st.progress(
                    graduation_progress / 100
                )


                st.write(
                    f"✅ {graduation_progress:.1f}% completed"
                )



                if new_overall_gpa >= 3.5:

                    st.success(
                        "🌟 Excellent work! Keep it up!"
                    )


                elif new_overall_gpa >= 3.0:

                    st.info(
                        "👏 Good progress! You're doing well."
                    )


                else:

                    st.warning(
                        "📚 Keep pushing, you can improve even more!"
                    )


            else:

                st.warning(
                    "Please enter valid subject credits."
                )



        st.markdown(
            """
            <div class="footer">
            All rights reserved © 2026
            </div>
            """,
            unsafe_allow_html=True
        )