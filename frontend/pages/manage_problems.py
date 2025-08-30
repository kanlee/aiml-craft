import streamlit as st
import json
from typing import Dict, Any

def show():
    st.header("📝 Manage Problems")
    
    tab1, tab2 = st.tabs(["Create Problem", "Edit Problems"])
    
    with tab1:
        create_problem_form()
    
    with tab2:
        edit_problems_section()

def create_problem_form():
    st.subheader("Create New Problem")
    
    with st.form("create_problem"):
        title = st.text_input("Problem Title", placeholder="e.g., Two Sum")
        
        problem_type = st.selectbox(
            "Problem Type",
            ["leetcode", "ml", "system_design"],
            format_func=lambda x: x.replace("_", " ").title()
        )
        
        difficulty = st.selectbox(
            "Difficulty",
            ["easy", "medium", "hard"],
            format_func=lambda x: x.title()
        )
        
        description = st.text_area(
            "Problem Description",
            placeholder="Describe the problem in detail...",
            height=200
        )
        
        tags_input = st.text_input(
            "Tags (comma-separated)",
            placeholder="array, hash-table, two-pointers"
        )
        tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
        
        function_signature = None
        if problem_type in ["leetcode", "ml"]:
            function_signature = st.text_area(
                "Function Signature",
                placeholder="def twoSum(nums: List[int], target: int) -> List[int]:",
                height=100
            )
        
        # Test Cases Section
        st.subheader("Test Cases")
        num_test_cases = st.number_input("Number of test cases", min_value=1, max_value=10, value=1)
        
        test_cases = []
        for i in range(int(num_test_cases)):
            st.markdown(f"**Test Case {i+1}**")
            col1, col2 = st.columns(2)
            
            with col1:
                input_data = st.text_area(
                    f"Input {i+1}",
                    placeholder='["2", "7", "11", "15"], 9',
                    key=f"input_{i}",
                    height=80
                )
            
            with col2:
                expected_output = st.text_area(
                    f"Expected Output {i+1}",
                    placeholder='[0, 1]',
                    key=f"output_{i}",
                    height=80
                )
            
            description = st.text_input(
                f"Test Case {i+1} Description (optional)",
                placeholder="Basic test case",
                key=f"desc_{i}"
            )
            
            if input_data and expected_output:
                test_cases.append({
                    "input_data": input_data,
                    "expected_output": expected_output,
                    "description": description
                })
        
        submitted = st.form_submit_button("Create Problem")
        
        if submitted:
            if not title or not description:
                st.error("Please fill in all required fields")
                return
            
            if not test_cases and problem_type in ["leetcode", "ml"]:
                st.error("Please add at least one test case for coding problems")
                return
            
            try:
                # Create problem
                problem_data = {
                    "title": title,
                    "description": description,
                    "problem_type": problem_type,
                    "difficulty": difficulty,
                    "tags": tags,
                    "function_signature": function_signature
                }
                
                created_problem = st.session_state.api_client.create_problem(problem_data)
                problem_id = created_problem["id"]
                
                # Create test cases
                for test_case in test_cases:
                    test_case_data = {
                        "problem_id": problem_id,
                        "input_data": test_case["input_data"],
                        "expected_output": test_case["expected_output"],
                        "description": test_case["description"]
                    }
                    st.session_state.api_client.create_test_case(test_case_data)
                
                st.success(f"Problem '{title}' created successfully!")
                st.rerun()
                
            except Exception as e:
                st.error(f"Error creating problem: {str(e)}")

def edit_problems_section():
    st.subheader("Edit Existing Problems")
    
    try:
        problems = st.session_state.api_client.get_problems()
        
        if not problems:
            st.info("No problems found. Create some problems first!")
            return
        
        # Filter controls
        col1, col2 = st.columns(2)
        with col1:
            type_filter = st.selectbox(
                "Filter by Type",
                ["all"] + ["leetcode", "ml", "system_design"],
                format_func=lambda x: "All Types" if x == "all" else x.replace("_", " ").title()
            )
        
        with col2:
            difficulty_filter = st.selectbox(
                "Filter by Difficulty",
                ["all"] + ["easy", "medium", "hard"],
                format_func=lambda x: "All Difficulties" if x == "all" else x.title()
            )
        
        # Apply filters
        filtered_problems = problems
        if type_filter != "all":
            filtered_problems = [p for p in filtered_problems if p["problem_type"] == type_filter]
        if difficulty_filter != "all":
            filtered_problems = [p for p in filtered_problems if p["difficulty"] == difficulty_filter]
        
        # Display problems
        for problem in filtered_problems:
            with st.expander(f"{problem['title']} ({problem['difficulty'].title()})"):
                st.write(f"**Type:** {problem['problem_type'].replace('_', ' ').title()}")
                st.write(f"**Tags:** {', '.join(problem['tags'])}")
                st.write(f"**Description:** {problem['description'][:200]}...")
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    if st.button(f"Edit {problem['id']}", key=f"edit_{problem['id']}"):
                        st.session_state.editing_problem = problem['id']
                
                with col2:
                    if st.button(f"View Test Cases {problem['id']}", key=f"view_tc_{problem['id']}"):
                        show_test_cases(problem['id'])
                
                with col3:
                    if st.button(f"Delete {problem['id']}", key=f"delete_{problem['id']}"):
                        if st.session_state.get(f"confirm_delete_{problem['id']}", False):
                            try:
                                st.session_state.api_client.delete_problem(problem['id'])
                                st.success("Problem deleted!")
                                st.rerun()
                            except Exception as e:
                                st.error(f"Error deleting problem: {str(e)}")
                        else:
                            st.session_state[f"confirm_delete_{problem['id']}"] = True
                            st.warning("Click again to confirm deletion")
    
    except Exception as e:
        st.error(f"Error loading problems: {str(e)}")

def show_test_cases(problem_id: int):
    try:
        test_cases = st.session_state.api_client.get_test_cases(problem_id)
        
        if not test_cases:
            st.info("No test cases found for this problem")
            return
        
        st.write("**Test Cases:**")
        for i, tc in enumerate(test_cases, 1):
            st.write(f"Test Case {i}:")
            st.write(f"- Input: `{tc['input_data']}`")
            st.write(f"- Expected: `{tc['expected_output']}`")
            if tc['description']:
                st.write(f"- Description: {tc['description']}")
            st.write("---")
    
    except Exception as e:
        st.error(f"Error loading test cases: {str(e)}")