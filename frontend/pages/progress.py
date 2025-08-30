import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
from collections import defaultdict, Counter

def show():
    st.header("📊 Progress Tracking")
    
    # Overview metrics
    show_overview_metrics()
    
    # Charts and visualizations
    show_progress_charts()
    
    # Detailed statistics
    show_detailed_stats()

def show_overview_metrics():
    st.subheader("Overall Progress")
    
    try:
        # Get all problems and attempts
        problems = st.session_state.api_client.get_problems()
        
        if not problems:
            st.info("No problems found. Create some problems and start practicing!")
            return
        
        # Calculate metrics
        total_problems = len(problems)
        
        # Get attempts for all problems
        all_attempts = []
        solved_problems = set()
        
        for problem in problems:
            try:
                attempts = st.session_state.api_client.get_attempts(problem['id'])
                all_attempts.extend(attempts)
                
                # Check if problem is solved (has at least one passing attempt)
                if any(attempt['passed'] for attempt in attempts):
                    solved_problems.add(problem['id'])
            except:
                continue
        
        solved_count = len(solved_problems)
        total_attempts = len(all_attempts)
        success_rate = (sum(1 for a in all_attempts if a['passed']) / total_attempts * 100) if total_attempts > 0 else 0
        
        # Display metrics in columns
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "Problems Solved",
                f"{solved_count}/{total_problems}",
                delta=f"{(solved_count/total_problems*100):.1f}%" if total_problems > 0 else "0%"
            )
        
        with col2:
            st.metric("Total Attempts", total_attempts)
        
        with col3:
            st.metric("Success Rate", f"{success_rate:.1f}%")
        
        with col4:
            recent_attempts = [a for a in all_attempts if a.get('created_at')]
            if recent_attempts:
                recent_count = len([a for a in recent_attempts if 
                                 datetime.fromisoformat(a['created_at'].replace('Z', '+00:00')) > 
                                 datetime.now().replace(tzinfo=None) - timedelta(days=7)])
                st.metric("Attempts This Week", recent_count)
            else:
                st.metric("Attempts This Week", 0)
        
        return problems, all_attempts, solved_problems
    
    except Exception as e:
        st.error(f"Error loading progress data: {str(e)}")
        return [], [], set()

def show_progress_charts():
    st.subheader("Progress Visualization")
    
    try:
        problems = st.session_state.api_client.get_problems()
        
        if not problems:
            return
        
        # Collect all data
        problem_data = []
        attempt_data = []
        
        for problem in problems:
            try:
                attempts = st.session_state.api_client.get_attempts(problem['id'])
                
                # Problem statistics
                total_attempts = len(attempts)
                passed_attempts = sum(1 for a in attempts if a['passed'])
                is_solved = passed_attempts > 0
                
                problem_data.append({
                    'title': problem['title'],
                    'type': problem['problem_type'],
                    'difficulty': problem['difficulty'],
                    'total_attempts': total_attempts,
                    'passed_attempts': passed_attempts,
                    'is_solved': is_solved
                })
                
                # Attempt data with timestamps
                for attempt in attempts:
                    if attempt.get('created_at'):
                        attempt_data.append({
                            'problem_title': problem['title'],
                            'problem_type': problem['problem_type'],
                            'difficulty': problem['difficulty'],
                            'passed': attempt['passed'],
                            'created_at': attempt['created_at'],
                            'execution_time': attempt.get('execution_time', 0)
                        })
            except:
                continue
        
        if not problem_data:
            st.info("No attempt data found.")
            return
        
        # Create visualizations
        col1, col2 = st.columns(2)
        
        with col1:
            # Problems by difficulty and status
            df_problems = pd.DataFrame(problem_data)
            
            # Count solved vs unsolved by difficulty
            difficulty_stats = df_problems.groupby(['difficulty', 'is_solved']).size().unstack(fill_value=0)
            difficulty_stats.index = difficulty_stats.index.str.title()
            difficulty_stats.columns = ['Unsolved', 'Solved']
            
            fig1 = px.bar(
                difficulty_stats,
                title="Problems by Difficulty",
                color_discrete_map={'Solved': '#2E8B57', 'Unsolved': '#CD5C5C'}
            )
            st.plotly_chart(fig1, use_container_width=True)
        
        with col2:
            # Problems by type
            type_counts = df_problems['type'].value_counts()
            type_counts.index = [t.replace('_', ' ').title() for t in type_counts.index]
            
            fig2 = px.pie(
                values=type_counts.values,
                names=type_counts.index,
                title="Problems by Type"
            )
            st.plotly_chart(fig2, use_container_width=True)
        
        # Attempt timeline
        if attempt_data:
            st.subheader("Attempt Timeline")
            
            df_attempts = pd.DataFrame(attempt_data)
            df_attempts['created_at'] = pd.to_datetime(df_attempts['created_at'])
            df_attempts['date'] = df_attempts['created_at'].dt.date
            
            # Daily attempts
            daily_attempts = df_attempts.groupby(['date', 'passed']).size().unstack(fill_value=0)
            
            if len(daily_attempts.columns) == 2:
                daily_attempts.columns = ['Failed', 'Passed']
                colors = ['#CD5C5C', '#2E8B57']
            else:
                colors = ['#CD5C5C'] if 'Failed' in daily_attempts.columns else ['#2E8B57']
            
            fig3 = px.bar(
                daily_attempts,
                title="Daily Attempts",
                color_discrete_sequence=colors
            )
            fig3.update_layout(xaxis_title="Date", yaxis_title="Number of Attempts")
            st.plotly_chart(fig3, use_container_width=True)
    
    except Exception as e:
        st.error(f"Error creating visualizations: {str(e)}")

def show_detailed_stats():
    st.subheader("Detailed Statistics")
    
    try:
        problems = st.session_state.api_client.get_problems()
        
        if not problems:
            return
        
        # Collect detailed statistics
        stats_data = []
        
        for problem in problems:
            try:
                attempts = st.session_state.api_client.get_attempts(problem['id'])
                
                if not attempts:
                    continue
                
                total_attempts = len(attempts)
                passed_attempts = sum(1 for a in attempts if a['passed'])
                success_rate = (passed_attempts / total_attempts * 100) if total_attempts > 0 else 0
                
                # Average execution time
                exec_times = [a.get('execution_time', 0) for a in attempts if a.get('execution_time')]
                avg_exec_time = sum(exec_times) / len(exec_times) if exec_times else 0
                
                # Latest attempt date
                latest_attempt = None
                if attempts and attempts[0].get('created_at'):
                    latest_attempt = attempts[0]['created_at']
                
                stats_data.append({
                    'Problem': problem['title'],
                    'Type': problem['problem_type'].replace('_', ' ').title(),
                    'Difficulty': problem['difficulty'].title(),
                    'Attempts': total_attempts,
                    'Passed': passed_attempts,
                    'Success Rate (%)': f"{success_rate:.1f}%",
                    'Avg Exec Time (s)': f"{avg_exec_time:.4f}",
                    'Status': '✅ Solved' if passed_attempts > 0 else '❌ Unsolved',
                    'Latest Attempt': latest_attempt[:10] if latest_attempt else 'Never'
                })
            except:
                continue
        
        if stats_data:
            df_stats = pd.DataFrame(stats_data)
            
            # Filters
            col1, col2, col3 = st.columns(3)
            
            with col1:
                type_filter = st.selectbox(
                    "Filter by Type",
                    ["All"] + list(df_stats['Type'].unique()),
                    key="stats_type_filter"
                )
            
            with col2:
                difficulty_filter = st.selectbox(
                    "Filter by Difficulty",
                    ["All"] + list(df_stats['Difficulty'].unique()),
                    key="stats_difficulty_filter"
                )
            
            with col3:
                status_filter = st.selectbox(
                    "Filter by Status",
                    ["All", "✅ Solved", "❌ Unsolved"],
                    key="stats_status_filter"
                )
            
            # Apply filters
            filtered_df = df_stats.copy()
            if type_filter != "All":
                filtered_df = filtered_df[filtered_df['Type'] == type_filter]
            if difficulty_filter != "All":
                filtered_df = filtered_df[filtered_df['Difficulty'] == difficulty_filter]
            if status_filter != "All":
                filtered_df = filtered_df[filtered_df['Status'] == status_filter]
            
            # Display table
            st.dataframe(
                filtered_df,
                use_container_width=True,
                hide_index=True
            )
            
            # Summary statistics
            if len(filtered_df) > 0:
                st.subheader("Summary")
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    solved_count = len(filtered_df[filtered_df['Status'] == '✅ Solved'])
                    total_count = len(filtered_df)
                    st.metric("Solved Problems", f"{solved_count}/{total_count}")
                
                with col2:
                    total_attempts = filtered_df['Attempts'].sum()
                    st.metric("Total Attempts", total_attempts)
                
                with col3:
                    avg_success = filtered_df['Success Rate (%)'].str.rstrip('%').astype(float).mean()
                    st.metric("Average Success Rate", f"{avg_success:.1f}%")
        else:
            st.info("No attempt data available for detailed statistics.")
    
    except Exception as e:
        st.error(f"Error loading detailed statistics: {str(e)}")