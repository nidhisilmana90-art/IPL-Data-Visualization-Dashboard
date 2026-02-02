import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import streamlit as st

# Page Configuration
st.set_page_config(page_title="IPL Data Dashboard", layout="wide", initial_sidebar_state="expanded")

# Styling
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'

# Data Loading with Caching
@st.cache_data
def load_data():
    """Load deliveries.csv with caching for performance"""
    return pd.read_csv('deliveries.csv')

scores = load_data()

# ===== HEADER =====
st.title("🏏 IPL Data Visualization Dashboard")
st.markdown("---")

# Sidebar Controls
st.sidebar.title("Dashboard Filters")
selected_section = st.sidebar.radio(
    "Select Analysis Section:",
    ["Overview", "Player Analysis", "Team Analysis", "Match Analysis", "Advanced Analytics"]
)

# ===== OVERVIEW SECTION =====
if selected_section == "Overview":
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Deliveries", f"{len(scores):,}")
    with col2:
        st.metric("Total Runs", int(scores['total_runs'].sum()))
    with col3:
        st.metric("Unique Teams", scores['batting_team'].nunique())
    with col4:
        st.metric("Total Matches", scores['match_id'].nunique())
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Runs Distribution per Delivery")
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.histplot(scores['total_runs'], bins=25, kde=True, ax=ax, color='steelblue')
        ax.set_title('Distribution of Runs per Delivery', fontsize=12, fontweight='bold')
        ax.set_xlabel('Runs')
        ax.set_ylabel('Frequency')
        st.pyplot(fig)
    
    with col2:
        st.subheader("Innings Comparison")
        fig, ax = plt.subplots(figsize=(10, 6))
        innings_data = scores.groupby('inning')['total_runs'].sum()
        sns.barplot(x=innings_data.index, y=innings_data.values, ax=ax, palette='husl')
        ax.set_title('Total Runs by Inning', fontsize=12, fontweight='bold')
        ax.set_xlabel('Inning')
        ax.set_ylabel('Total Runs')
        st.pyplot(fig)

# ===== PLAYER ANALYSIS SECTION =====
elif selected_section == "Player Analysis":
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Top 10 Batsmen by Runs")
        fig, ax = plt.subplots(figsize=(12, 7))
        top_batsmen = scores.groupby('batsman')['total_runs'].sum().nlargest(10)
        sns.barplot(y=top_batsmen.index, x=top_batsmen.values, ax=ax, palette='viridis')
        ax.set_title('Top 10 Batsmen by Total Runs', fontsize=12, fontweight='bold')
        ax.set_xlabel('Total Runs')
        st.pyplot(fig)
    
    with col2:
        st.subheader("Top 10 Bowlers (Runs Conceded)")
        fig, ax = plt.subplots(figsize=(12, 7))
        top_bowlers = scores.groupby('bowler')['total_runs'].sum().nlargest(10)
        sns.barplot(y=top_bowlers.index, x=top_bowlers.values, ax=ax, palette='rocket')
        ax.set_title('Top 10 Bowlers by Runs Conceded', fontsize=12, fontweight='bold')
        ax.set_xlabel('Runs Conceded')
        st.pyplot(fig)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Dismissals Analysis")
        fig, ax = plt.subplots(figsize=(12, 7))
        dismissals = scores[scores['dismissal_kind'].notna()]['dismissal_kind'].value_counts().head(8)
        sns.barplot(y=dismissals.index, x=dismissals.values, ax=ax, palette='Set2')
        ax.set_title('Top Dismissal Types', fontsize=12, fontweight='bold')
        ax.set_xlabel('Count')
        st.pyplot(fig)
    
    with col2:
        st.subheader("Top Dismissed Players")
        fig, ax = plt.subplots(figsize=(12, 7))
        top_dismissed = scores[scores['player_dismissed'].notna()]['player_dismissed'].value_counts().head(10)
        sns.barplot(y=top_dismissed.index, x=top_dismissed.values, ax=ax, palette='coolwarm')
        ax.set_title('Top 10 Dismissed Players', fontsize=12, fontweight='bold')
        ax.set_xlabel('Dismissals')
        st.pyplot(fig)

# ===== TEAM ANALYSIS SECTION =====
elif selected_section == "Team Analysis":
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Batting Performance by Team")
        fig, ax = plt.subplots(figsize=(12, 7))
        batting_runs = scores.groupby('batting_team')['total_runs'].sum().sort_values(ascending=False).head(10)
        sns.barplot(y=batting_runs.index, x=batting_runs.values, ax=ax, palette='Blues_d')
        ax.set_title('Top 10 Teams - Batting Runs', fontsize=12, fontweight='bold')
        ax.set_xlabel('Total Runs')
        st.pyplot(fig)
    
    with col2:
        st.subheader("Bowling Performance by Team")
        fig, ax = plt.subplots(figsize=(12, 7))
        bowling_runs = scores.groupby('bowling_team')['total_runs'].sum().sort_values(ascending=False).head(10)
        sns.barplot(y=bowling_runs.index, x=bowling_runs.values, ax=ax, palette='Reds_d')
        ax.set_title('Top 10 Teams - Runs Conceded', fontsize=12, fontweight='bold')
        ax.set_xlabel('Total Runs')
        st.pyplot(fig)

# ===== MATCH ANALYSIS SECTION =====
elif selected_section == "Match Analysis":
    st.subheader("Runs Progression by Over")
    fig, ax = plt.subplots(figsize=(14, 6))
    runs_by_over = scores.groupby('over')['total_runs'].sum()
    ax.plot(runs_by_over.index, runs_by_over.values, marker='o', linewidth=2.5, markersize=5, color='darkblue')
    ax.fill_between(runs_by_over.index, runs_by_over.values, alpha=0.3, color='steelblue')
    ax.set_title('Total Runs Scored by Over Number', fontsize=12, fontweight='bold')
    ax.set_xlabel('Over Number')
    ax.set_ylabel('Total Runs')
    ax.grid(True, alpha=0.3)
    st.pyplot(fig)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Runs by Match")
        fig, ax = plt.subplots(figsize=(12, 7))
        match_runs = scores.groupby('match_id')['total_runs'].sum().sort_values(ascending=False).head(10)
        sns.barplot(y=match_runs.index, x=match_runs.values, ax=ax, palette='twilight')
        ax.set_title('Top 10 Matches by Total Runs', fontsize=12, fontweight='bold')
        ax.set_xlabel('Total Runs')
        st.pyplot(fig)
    
    with col2:
        st.subheader("Extras Breakdown")
        fig, ax = plt.subplots(figsize=(12, 6))
        extras_cols = ['wide_runs', 'bye_runs', 'legbye_runs', 'noball_runs', 'penalty_runs']
        extras_totals = [scores[col].sum() for col in extras_cols]
        colors = sns.color_palette('husl', len(extras_cols))
        ax.bar(range(len(extras_cols)), extras_totals, color=colors)
        ax.set_xticks(range(len(extras_cols)))
        ax.set_xticklabels(extras_cols, rotation=45, ha='right')
        ax.set_title('Total Extras by Type', fontsize=12, fontweight='bold')
        ax.set_ylabel('Total Runs')
        st.pyplot(fig)

# ===== ADVANCED ANALYTICS SECTION =====
elif selected_section == "Advanced Analytics":
    st.subheader("Runs by Over and Inning")
    fig, ax = plt.subplots(figsize=(14, 6))
    for inning in sorted(scores['inning'].unique()):
        inning_data = scores[scores['inning'] == inning].groupby('over')['total_runs'].sum()
        ax.plot(inning_data.index, inning_data.values, marker='o', label=f'Inning {int(inning)}', linewidth=2.5)
    ax.set_title('Runs Progression: Inning 1 vs Inning 2', fontsize=12, fontweight='bold')
    ax.set_xlabel('Over Number')
    ax.set_ylabel('Total Runs')
    ax.legend()
    ax.grid(True, alpha=0.3)
    st.pyplot(fig)
    
    st.markdown("---")
    
    st.subheader("Batsman vs Bowler Matchup (Top Players)")
    fig, ax = plt.subplots(figsize=(14, 7))
    top_batsmen = scores['batsman'].value_counts().head(5).index
    top_bowlers = scores['bowler'].value_counts().head(5).index
    matchup_data = scores[(scores['batsman'].isin(top_batsmen)) & (scores['bowler'].isin(top_bowlers))]
    sns.barplot(data=matchup_data, x='batsman', y='total_runs', hue='bowler', estimator=np.sum, ax=ax, palette='Set2')
    ax.set_title('Top Batsmen vs Top Bowlers (Runs Scored)', fontsize=12, fontweight='bold')
    ax.set_xlabel('Batsman')
    ax.set_ylabel('Total Runs')
    st.pyplot(fig)

# ===== FOOTER =====
st.markdown("---")
st.markdown("<p style='text-align: center; color: gray; font-size: 12px;'>IPL Data Analysis Dashboard | Delivery-level cricket statistics</p>", unsafe_allow_html=True)






