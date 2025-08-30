import streamlit as st
from streamlit_ace import st_ace
import json

def show():
    st.header("💻 Practice Problems")
    
    # Problem selection
    select_problem_section()
    
    # If a problem is selected, show the practice interface
    if 'selected_problem' in st.session_state and st.session_state.selected_problem:
        show_practice_interface()

def select_problem_section():
    st.subheader("Select a Problem")
    
    try:
        problems = st.session_state.api_client.get_problems()
        
        if not problems:
            st.warning("No problems found. Please create some problems first!")
            return
        
        # Filter controls
        col1, col2, col3 = st.columns(3)
        
        with col1:
            type_filter = st.selectbox(
                "Problem Type",
                ["all"] + ["leetcode", "ml", "system_design"],
                format_func=lambda x: "All Types" if x == "all" else x.replace("_", " ").title(),
                key="practice_type_filter"
            )
        
        with col2:
            difficulty_filter = st.selectbox(
                "Difficulty",
                ["all"] + ["easy", "medium", "hard"],
                format_func=lambda x: "All Difficulties" if x == "all" else x.title(),
                key="practice_difficulty_filter"
            )
        
        with col3:
            sort_by = st.selectbox(
                "Sort by",
                ["title", "difficulty", "created_at"],
                format_func=lambda x: x.replace("_", " ").title()
            )
        
        # Apply filters
        filtered_problems = problems
        if type_filter != "all":
            filtered_problems = [p for p in filtered_problems if p["problem_type"] == type_filter]
        if difficulty_filter != "all":
            filtered_problems = [p for p in filtered_problems if p["difficulty"] == difficulty_filter]
        
        # Sort problems
        if sort_by == "difficulty":
            difficulty_order = {"easy": 1, "medium": 2, "hard": 3}
            filtered_problems.sort(key=lambda p: difficulty_order.get(p["difficulty"], 0))
        elif sort_by == "title":
            filtered_problems.sort(key=lambda p: p["title"])
        elif sort_by == "created_at":
            filtered_problems.sort(key=lambda p: p.get("created_at", ""), reverse=True)
        
        # Problem selection
        if filtered_problems:
            problem_options = [
                f"{p['title']} ({p['difficulty'].title()}) - {p['problem_type'].replace('_', ' ').title()}"
                for p in filtered_problems
            ]
            
            selected_idx = st.selectbox(
                "Choose a problem:",
                range(len(problem_options)),
                format_func=lambda i: problem_options[i],
                key="problem_selector"
            )
            
            if st.button("Start Practice"):
                st.session_state.selected_problem = filtered_problems[selected_idx]
                st.session_state.user_code = st.session_state.selected_problem.get('function_signature', '')
                st.rerun()
        else:
            st.info("No problems match the selected filters.")
    
    except Exception as e:
        st.error(f"Error loading problems: {str(e)}")

def show_practice_interface():
    problem = st.session_state.selected_problem
    
    # Problem header
    col1, col2 = st.columns([3, 1])
    with col1:
        st.title(problem['title'])
    with col2:
        if st.button("← Back to Problems"):
            del st.session_state.selected_problem
            if 'user_code' in st.session_state:
                del st.session_state.user_code
            st.rerun()
    
    # Problem info
    col1, col2, col3 = st.columns(3)
    with col1:
        difficulty_color = {"easy": "🟢", "medium": "🟡", "hard": "🔴"}
        st.write(f"**Difficulty:** {difficulty_color.get(problem['difficulty'], '')} {problem['difficulty'].title()}")
    with col2:
        st.write(f"**Type:** {problem['problem_type'].replace('_', ' ').title()}")
    with col3:
        if problem['tags']:
            st.write(f"**Tags:** {', '.join(problem['tags'])}")
    
    # Problem description
    st.subheader("Problem Description")
    st.markdown(problem['description'])
    
    # Show test cases for coding problems
    if problem['problem_type'] in ['leetcode', 'ml']:
        show_test_cases_section(problem['id'])
        show_code_editor(problem)
    else:
        show_system_design_interface(problem)

def show_test_cases_section(problem_id: int):
    st.subheader("Test Cases")
    
    try:
        test_cases = st.session_state.api_client.get_test_cases(problem_id)
        
        if test_cases:
            for i, tc in enumerate(test_cases, 1):
                with st.expander(f"Test Case {i}"):
                    st.write(f"**Input:** `{tc['input_data']}`")
                    st.write(f"**Expected Output:** `{tc['expected_output']}`")
                    if tc['description']:
                        st.write(f"**Description:** {tc['description']}")
        else:
            st.warning("No test cases found for this problem.")
    
    except Exception as e:
        st.error(f"Error loading test cases: {str(e)}")

def show_code_editor(problem):
    st.subheader("Code Editor")
    
    # Initialize code in session state
    if 'user_code' not in st.session_state:
        st.session_state.user_code = problem.get('function_signature', '')
    
    # Code editor
    user_code = st_ace(
        value=st.session_state.user_code,
        language='python',
        theme='monokai',
        key='code_editor',
        height=400,
        auto_update=True,
        font_size=14,
        tab_size=4,
        show_gutter=True,
        show_print_margin=True,
        wrap=False,
        annotations=None
    )
    
    # Update session state when code changes
    if user_code != st.session_state.user_code:
        st.session_state.user_code = user_code
    
    # Control buttons
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        if st.button("🏃 Run Code", type="primary"):
            run_code(problem['id'], user_code)
    
    with col2:
        if st.button("💾 Save Solution"):
            save_solution(problem['id'], user_code)
    
    with col3:
        if st.button("📊 View Attempts"):
            show_attempt_history(problem['id'])

def run_code(problem_id: int, code: str):
    if not code.strip():
        st.error("Please enter some code before running.")
        return
    
    with st.spinner("Running your code..."):
        try:
            result = st.session_state.api_client.run_code(problem_id, code)
            
            st.subheader("Test Results")
            
            results = result['results']
            
            # Overall result
            if results['overall_passed']:
                st.success(f"✅ All tests passed! ({results['passed']}/{results['total']})")
            else:
                st.error(f"❌ Some tests failed ({results['passed']}/{results['total']})")
            
            # Detailed results
            for detail in results['details']:
                test_num = detail['test_case']
                passed = detail['passed']
                
                status = "✅ PASSED" if passed else "❌ FAILED"
                
                with st.expander(f"Test Case {test_num} - {status}"):
                    st.write(f"**Input:** `{detail['input']}`")
                    st.write(f"**Expected:** `{detail['expected']}`")
                    st.write(f"**Your Output:** `{detail['actual']}`")
                    st.write(f"**Execution Time:** {detail['execution_time']:.4f}s")
                    
                    if detail.get('error'):
                        st.error(f"**Error:** {detail['error']}")
        
        except Exception as e:
            st.error(f"Error running code: {str(e)}")

def save_solution(problem_id: int, code: str):
    # For now, just show a success message
    # In a full implementation, you'd save to a solutions table
    st.success("Solution saved! (Note: Full solution saving not implemented yet)")

def show_attempt_history(problem_id: int):
    try:
        attempts = st.session_state.api_client.get_attempts(problem_id)
        
        if not attempts:
            st.info("No previous attempts found.")
            return
        
        st.subheader("Previous Attempts")
        
        for i, attempt in enumerate(attempts[:5]):  # Show last 5 attempts
            status = "✅ PASSED" if attempt['passed'] else "❌ FAILED"
            created_at = attempt.get('created_at', 'Unknown time')
            
            with st.expander(f"Attempt {i+1} - {status} - {created_at}"):
                st.code(attempt['code'], language='python')
                if attempt.get('error_message'):
                    st.error(f"Error: {attempt['error_message']}")
                if attempt.get('execution_time'):
                    st.write(f"Execution time: {attempt['execution_time']:.4f}s")
    
    except Exception as e:
        st.error(f"Error loading attempts: {str(e)}")

def show_system_design_interface(problem):
    st.subheader("System Design Solution")
    
    # For system design problems, provide a text area for the solution
    solution = st.text_area(
        "Your Solution",
        placeholder="Describe your system design approach, architecture, components, etc.",
        height=400,
        key="system_design_solution"
    )
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("💾 Save Solution"):
            if solution.strip():
                st.success("System design solution saved!")
                # In a full implementation, save to database
            else:
                st.warning("Please enter a solution before saving.")
    
    with col2:
        if st.button("📝 Add Notes"):
            notes = st.text_area("Additional Notes", key="system_design_notes")
            if st.button("Save Notes"):
                st.success("Notes saved!")