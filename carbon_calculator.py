import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

# Page configuration
st.set_page_config(page_title="Digital Carbon Footprint Calculator", page_icon="💻", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #1976D2;
        color: white;
        font-weight: bold;
        padding: 0.5rem;
        border-radius: 8px;
    }
    .metric-card {
        background-color: #f0f4f8;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 4px solid #1976D2;
    }
    .hero-section {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        margin-bottom: 2rem;
    }
    .category-header {
        background-color: #e3f2fd;
        padding: 15px;
        border-radius: 8px;
        margin: 15px 0;
        border-left: 4px solid #1976D2;
    }
    </style>
    """, unsafe_allow_html=True)
# Initialize session state
if 'calculated' not in st.session_state:
    st.session_state.calculated = False
if 'results' not in st.session_state:
    st.session_state.results = {}

# Digital emission factors (grams CO2 per unit)
EMISSION_FACTORS = {
    # Streaming (per hour)
    'video_streaming_hd': 36,      # HD video streaming
    'video_streaming_4k': 97,      # 4K video streaming
    'video_streaming_sd': 12,      # SD video streaming
    'music_streaming': 3,          # Audio streaming
    
    # Video calls (per hour)
    'video_call_hd': 150,          # HD video call
    'video_call_sd': 50,           # SD video call
    'audio_call': 10,              # Audio only call
    
    # Social Media (per hour)
    'social_media_browsing': 13,   # Scrolling feeds
    'social_media_posting': 20,    # Posting content
    'stories_viewing': 5,          # Viewing stories
    
    # Gaming (per hour)
    'gaming_console': 80,          # Console gaming
    'gaming_pc_high': 100,         # High-end PC gaming
    'gaming_pc_low': 40,           # Low-end PC gaming
    'mobile_gaming': 5,            # Mobile gaming
    'cloud_gaming': 120,           # Cloud gaming services
    
    # Gen AI (per query/usage)
    'chatgpt_query': 5,            # ChatGPT query
    'image_generation': 150,       # AI image generation
    'video_generation': 300,       # AI video generation
    'code_generation': 8,          # Code generation
    
    # Email and messaging (per unit)
    'email_send': 4,               # Sending an email
    'email_attachment': 50,        # Email with large attachment
    'instant_message': 0.2,        # Text message
    
    # Cloud storage (per GB per month)
    'cloud_storage': 200,          # Cloud storage
    
    # Web browsing (per hour)
    'web_browsing': 20,            # General web browsing
    'online_shopping': 25,         # Online shopping
    
    # Downloads (per GB)
    'data_download': 300,          # Downloading data
    'data_upload': 300,            # Uploading data
}

# Hero section
st.markdown("""
    <div class='hero-section'>
        <h1>💻 Digital Carbon Footprint Calculator</h1>
        <p style='font-size: 1.2rem;'>Measure the environmental impact of your digital lifestyle</p>
        <p>Every click, stream, and scroll has a carbon footprint. Let's calculate yours!</p>
    </div>
    """, unsafe_allow_html=True)

# Create tabs
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📱 Social Media", 
    "🎮 Gaming", 
    "📹 Streaming & Calls", 
    "🤖 AI Usage", 
    "💾 Digital Habits",
    "📊 Results"
])

with tab1:
    st.markdown("<div class='category-header'><h2 style='color: #1976D2; margin: 0;'>📱 Social Media Usage</h2></div>", unsafe_allow_html=True)
    st.markdown("How much time do you spend on social platforms daily?")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Browsing & Scrolling")
        facebook_time = st.slider("Facebook/Meta (hours/day)", 0.0, 8.0, 1.0, 0.25)
        instagram_time = st.slider("Instagram (hours/day)", 0.0, 8.0, 0.5, 0.25)
        twitter_time = st.slider("Twitter/X (hours/day)", 0.0, 8.0, 0.5, 0.25)
        tiktok_time = st.slider("TikTok (hours/day)", 0.0, 8.0, 0.75, 0.25)
        linkedin_time = st.slider("LinkedIn (hours/day)", 0.0, 4.0, 0.25, 0.25)
        
    with col2:
        st.subheader("📤 Content Creation")
        posts_per_day = st.number_input("Posts/Stories per day", 0, 50, 5, help="Photos, videos, status updates")
        stories_viewed = st.number_input("Stories viewed per day", 0, 200, 30)
        reels_watched = st.number_input("Reels/Shorts watched per day", 0, 100, 20)
        
        st.subheader("📸 Content Type")
        video_posts_ratio = st.slider("% of posts that are videos", 0, 100, 30)

with tab2:
    st.markdown("<div class='category-header'><h2 style='color: #1976D2; margin: 0;'>🎮 Gaming</h2></div>", unsafe_allow_html=True)
    st.markdown("Track your gaming habits across different platforms")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎯 Gaming Time (hours/week)")
        console_gaming = st.number_input("Console Gaming (PS5, Xbox, Switch)", 0, 100, 5)
        pc_gaming_high = st.number_input("High-end PC Gaming (RTX, high settings)", 0, 100, 3)
        pc_gaming_low = st.number_input("Casual PC Gaming (low-medium settings)", 0, 100, 2)
        mobile_gaming = st.number_input("Mobile Gaming", 0, 100, 7)
        cloud_gaming = st.number_input("Cloud Gaming (Stadia, GeForce Now, Xbox Cloud)", 0, 100, 2)
    
    with col2:
        st.subheader("🎮 Gaming Habits")
        online_multiplayer = st.slider("% of gaming that's online multiplayer", 0, 100, 60)
        downloads_per_month = st.number_input("Game downloads per month (50GB avg)", 0, 20, 2)
        streaming_gameplay = st.number_input("Hours streaming gameplay (Twitch/YouTube) per week", 0, 50, 0)

with tab3:
    st.markdown("<div class='category-header'><h2 style='color: #1976D2; margin: 0;'>📹 Streaming & Video Calls</h2></div>", unsafe_allow_html=True)

    st.markdown("Your video and audio streaming habits have a significant carbon footprint")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎬 Video Streaming (hours/day)")
        netflix_hd = st.number_input("Netflix/Prime HD", 0.0, 12.0, 2.0, 0.5)
        netflix_4k = st.number_input("Netflix/Prime 4K", 0.0, 12.0, 0.5, 0.5)
        youtube = st.number_input("YouTube", 0.0, 12.0, 2.0, 0.5)
        
        st.subheader("🎵 Audio Streaming (hours/day)")
        music_streaming = st.number_input("Spotify/Apple Music", 0.0, 12.0, 2.0, 0.5)
        podcast_streaming = st.number_input("Podcasts", 0.0, 8.0, 0.5, 0.25)
    
    with col2:
        st.subheader("📞 Video Calls (hours/week)")
        zoom_hd = st.number_input("Zoom/Teams HD", 0, 100, 10)
        zoom_sd = st.number_input("Zoom/Teams SD (bandwidth saver)", 0, 100, 5)
        facetime = st.number_input("FaceTime/WhatsApp Video", 0, 100, 3)
        audio_calls = st.number_input("Audio-only calls", 0, 100, 2)

with tab4:
    st.markdown("<div class='category-header'><h2 style='color: #1976D2; margin: 0;'>🤖 AI & Generative AI Usage</h2></div>", unsafe_allow_html=True)

    st.markdown("AI tools consume significant energy for training and inference")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("💬 Text AI (per week)")
        chatgpt_queries = st.number_input("ChatGPT/Claude queries", 0, 1000, 50, help="Text-based AI conversations")
        code_generation = st.number_input("Code generation queries (GitHub Copilot, etc.)", 0, 500, 20)
        search_ai = st.number_input("AI-powered searches (Perplexity, Bing AI)", 0, 500, 30)
    
    with col2:
        st.subheader("🎨 Creative AI (per week)")
        image_generation = st.number_input("AI image generations (Midjourney, DALL-E)", 0, 200, 10)
        video_generation = st.number_input("AI video generations (Runway, Pika)", 0, 50, 2)
        music_generation = st.number_input("AI music/audio generations", 0, 100, 5)
    
    st.info("💡 **Did you know?** A single AI image generation can consume as much energy as charging your smartphone!")

with tab5:
    st.markdown("<div class='category-header'><h2 style='color: #1976D2; margin: 0;'>💾 Other Digital Habits</h2></div>", unsafe_allow_html=True)
    st.markdown("Everyday digital activities also contribute to your carbon footprint")
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📧 Email & Messaging")
        emails_sent = st.number_input("Emails sent per day", 0, 500, 20)
        emails_with_attachments = st.number_input("Emails with large attachments per day", 0, 50, 3)
        instant_messages = st.number_input("Instant messages per day", 0, 1000, 100)
        
        st.subheader("🌐 Web Browsing")
        web_browsing_hours = st.number_input("General web browsing (hours/day)", 0.0, 12.0, 2.0, 0.5)
        online_shopping_hours = st.number_input("Online shopping (hours/week)", 0.0, 20.0, 2.0, 0.5)
    
    with col2:
        st.subheader("☁️ Cloud Storage")
        cloud_storage_gb = st.number_input("Total cloud storage used (GB)", 0, 5000, 100, 50)
        
        st.subheader("📥 Downloads & Uploads")
        downloads_gb_month = st.number_input("Data downloaded per month (GB)", 0, 1000, 50, 10)
        uploads_gb_month = st.number_input("Data uploaded per month (GB)", 0, 500, 20, 5)
        
        st.subheader("📱 Device Usage")
        num_devices = st.number_input("Number of connected devices", 1, 20, 4, help="Smartphones, tablets, laptops, smart home devices")

with tab6:
    st.header("📊 Your Digital Carbon Footprint")
    
    if st.button("🌍 Calculate My Digital Footprint", type="primary"):
        # Social Media Calculations (annual in kg)
        social_browsing = (facebook_time + instagram_time + twitter_time + 
                          tiktok_time + linkedin_time) * 365 * EMISSION_FACTORS['social_media_browsing'] / 1000
        
        social_posting = posts_per_day * 365 * EMISSION_FACTORS['social_media_posting'] / 1000
        stories = stories_viewed * 365 * EMISSION_FACTORS['stories_viewing'] / 1000
        reels = reels_watched * 365 * EMISSION_FACTORS['social_media_browsing'] * 1.5 / 1000  # Reels use more data
        
        social_total = social_browsing + social_posting + stories + reels
        
        # Gaming Calculations (annual in kg)
        gaming_console_emissions = console_gaming * 52 * EMISSION_FACTORS['gaming_console'] / 1000
        gaming_pc_high_emissions = pc_gaming_high * 52 * EMISSION_FACTORS['gaming_pc_high'] / 1000
        gaming_pc_low_emissions = pc_gaming_low * 52 * EMISSION_FACTORS['gaming_pc_low'] / 1000
        gaming_mobile_emissions = mobile_gaming * 52 * EMISSION_FACTORS['mobile_gaming'] / 1000
        gaming_cloud_emissions = cloud_gaming * 52 * EMISSION_FACTORS['cloud_gaming'] / 1000
        gaming_downloads = downloads_per_month * 12 * 50 * EMISSION_FACTORS['data_download'] / 1000
        gaming_streaming = streaming_gameplay * 52 * EMISSION_FACTORS['video_streaming_hd'] * 2 / 1000  # Streaming uses 2x
        
        gaming_total = (gaming_console_emissions + gaming_pc_high_emissions + 
                       gaming_pc_low_emissions + gaming_mobile_emissions + 
                       gaming_cloud_emissions + gaming_downloads + gaming_streaming)
        
        # Streaming & Calls (annual in kg)
        streaming_hd_emissions = netflix_hd * 365 * EMISSION_FACTORS['video_streaming_hd'] / 1000
        streaming_4k_emissions = netflix_4k * 365 * EMISSION_FACTORS['video_streaming_4k'] / 1000
        youtube_emissions = youtube * 365 * EMISSION_FACTORS['video_streaming_hd'] / 1000
        music_emissions = (music_streaming + podcast_streaming) * 365 * EMISSION_FACTORS['music_streaming'] / 1000
        
        video_call_emissions = ((zoom_hd * EMISSION_FACTORS['video_call_hd'] + 
                                zoom_sd * EMISSION_FACTORS['video_call_sd'] + 
                                facetime * EMISSION_FACTORS['video_call_sd']) * 52 + 
                               audio_calls * 52 * EMISSION_FACTORS['audio_call']) / 1000
        
        streaming_total = (streaming_hd_emissions + streaming_4k_emissions + 
                          youtube_emissions + music_emissions + video_call_emissions)
        
        # AI Usage (annual in kg)
        ai_text = (chatgpt_queries + search_ai) * 52 * EMISSION_FACTORS['chatgpt_query'] / 1000
        ai_code = code_generation * 52 * EMISSION_FACTORS['code_generation'] / 1000
        ai_images = image_generation * 52 * EMISSION_FACTORS['image_generation'] / 1000
        ai_videos = video_generation * 52 * EMISSION_FACTORS['video_generation'] / 1000
        ai_music = music_generation * 52 * EMISSION_FACTORS['chatgpt_query'] / 1000
        
        ai_total = ai_text + ai_code + ai_images + ai_videos + ai_music
        
        # Digital Habits (annual in kg)
        email_emissions = (emails_sent * 365 * EMISSION_FACTORS['email_send'] + 
                          emails_with_attachments * 365 * EMISSION_FACTORS['email_attachment']) / 1000
        messaging_emissions = instant_messages * 365 * EMISSION_FACTORS['instant_message'] / 1000
        browsing_emissions = web_browsing_hours * 365 * EMISSION_FACTORS['web_browsing'] / 1000
        shopping_emissions = online_shopping_hours * 52 * EMISSION_FACTORS['online_shopping'] / 1000
        cloud_emissions = cloud_storage_gb * 12 * EMISSION_FACTORS['cloud_storage'] / 1000
        download_emissions = downloads_gb_month * 12 * EMISSION_FACTORS['data_download'] / 1000
        upload_emissions = uploads_gb_month * 12 * EMISSION_FACTORS['data_upload'] / 1000
        
        digital_habits_total = (email_emissions + messaging_emissions + browsing_emissions + 
                               shopping_emissions + cloud_emissions + download_emissions + upload_emissions)
        
        # Total
        total_emissions = social_total + gaming_total + streaming_total + ai_total + digital_habits_total
        
        # Store results
        st.session_state.results = {
            'social': social_total,
            'gaming': gaming_total,
            'streaming': streaming_total,
            'ai': ai_total,
            'digital_habits': digital_habits_total,
            'total': total_emissions,
            'breakdown': {
                'Social Media Browsing': social_browsing,
                'Social Content Creation': social_posting + stories + reels,
                'Console Gaming': gaming_console_emissions,
                'PC Gaming': gaming_pc_high_emissions + gaming_pc_low_emissions,
                'Mobile Gaming': gaming_mobile_emissions,
                'Cloud Gaming': gaming_cloud_emissions,
                'Video Streaming': streaming_hd_emissions + streaming_4k_emissions + youtube_emissions,
                'Music/Podcasts': music_emissions,
                'Video Calls': video_call_emissions,
                'AI Text': ai_text + ai_code,
                'AI Creative': ai_images + ai_videos + ai_music,
                'Email': email_emissions,
                'Cloud Storage': cloud_emissions,
                'Downloads/Uploads': download_emissions + upload_emissions,
                'Web Browsing': browsing_emissions + shopping_emissions,
            }
        }
        st.session_state.calculated = True
    
    if st.session_state.calculated:
        results = st.session_state.results
        
        # Display total with comparison
        st.markdown("## 🌍 Your Annual Digital Carbon Footprint")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Emissions", f"{results['total']:.1f} kg CO₂", 
                     help="Total annual digital CO₂ emissions")
        
        with col2:
            trees_needed = results['total'] / 21  # One tree absorbs ~21kg CO2/year
            st.metric("Trees to Offset", f"{trees_needed:.0f} trees", 
                     help="Trees needed to offset your digital footprint")
        
        with col3:
            km_driven = results['total'] / 0.12  # Average car emits 120g CO2/km
            st.metric("Equivalent to", f"{km_driven:.0f} km driven", 
                     help="Equivalent car kilometers")
        
        with col4:
            phone_charges = results['total'] * 1000 / 8  # 8g per phone charge
            st.metric("Phone Charges", f"{phone_charges:,.0f}", 
                     help="Equivalent smartphone charges")
        
        st.markdown("---")
        
        # Main category breakdown
        col1, col2 = st.columns(2)
        
        with col1:
            # Pie chart
            fig_pie = go.Figure(data=[go.Pie(
                labels=['Social Media', 'Gaming', 'Streaming & Calls', 'AI Usage', 'Digital Habits'],
                values=[results['social'], results['gaming'], results['streaming'], 
                       results['ai'], results['digital_habits']],
                hole=.4,
                marker=dict(colors=['#FF6B9D', '#C44569', '#4834DF', '#FFA502', '#26C281'])
            )])
            fig_pie.update_layout(
                title="Emissions by Category",
                height=400,
                showlegend=True
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            # Bar chart
            categories = ['Social Media', 'Gaming', 'Streaming\n& Calls', 'AI Usage', 'Digital\nHabits']
            values = [results['social'], results['gaming'], results['streaming'], 
                     results['ai'], results['digital_habits']]
            
            fig_bar = go.Figure(data=[
                go.Bar(
                    x=categories, 
                    y=values, 
                    marker_color=['#FF6B9D', '#C44569', '#4834DF', '#FFA502', '#26C281'],
                    text=[f'{v:.1f}' for v in values],
                    textposition='auto',
                )
            ])
            fig_bar.update_layout(
                title="Annual Emissions (kg CO₂)",
                yaxis_title="kg CO₂",
                height=400
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        
        # Detailed breakdown
        st.markdown("### 📈 Detailed Activity Breakdown")
        
        breakdown_df = pd.DataFrame(
            list(results['breakdown'].items()),
            columns=['Activity', 'Emissions (kg CO₂)']
        ).sort_values('Emissions (kg CO₂)', ascending=False)
        
        fig_detailed = px.bar(
            breakdown_df.head(10),
            x='Emissions (kg CO₂)',
            y='Activity',
            orientation='h',
            title='Top 10 Activities by Emissions',
            color='Emissions (kg CO₂)',
            color_continuous_scale='RdYlGn_r'
        )
        fig_detailed.update_layout(height=500)
        st.plotly_chart(fig_detailed, use_container_width=True)
        
        # Recommendations
        st.markdown("### 💡 Personalized Recommendations to Reduce Your Digital Footprint")
        
        recommendations = []
        
        if results['streaming'] > 100:
            recommendations.append({
                'icon': '📹',
                'title': 'Optimize Video Quality',
                'tip': 'Stream in HD instead of 4K when possible, and use audio-only for music',
                'impact': f'Could save {results['streaming'] * 0.3:.1f} kg CO₂/year',
                'action': 'Adjust streaming quality in app settings'
            })
        
        if results['gaming'] > 50:
            recommendations.append({
                'icon': '🎮',
                'title': 'Smart Gaming Choices',
                'tip': 'Prefer local gaming over cloud gaming, and turn off consoles when not in use',
                'impact': f'Could save {results['gaming'] * 0.25:.1f} kg CO₂/year',
                'action': 'Enable power-saving modes on gaming devices'
            })
        
        if results['social'] > 30:
            recommendations.append({
                'icon': '📱',
                'title': 'Mindful Social Media',
                'tip': 'Reduce autoplay videos, limit screen time, and use lite versions of apps',
                'impact': f'Could save {results['social'] * 0.4:.1f} kg CO₂/year',
                'action': 'Enable data saver mode in social media apps'
            })
        
        if results['ai'] > 20:
            recommendations.append({
                'icon': '🤖',
                'title': 'Efficient AI Usage',
                'tip': 'Be specific in prompts to reduce iterations, batch similar queries',
                'impact': f'Could save {results['ai'] * 0.35:.1f} kg CO₂/year',
                'action': 'Use AI tools purposefully, not recreationally'
            })
        
        if results['digital_habits'] > 40:
            recommendations.append({
                'icon': '☁️',
                'title': 'Clean Digital Space',
                'tip': 'Delete unused files from cloud storage, unsubscribe from unwanted emails',
                'impact': f'Could save {results['digital_habits'] * 0.3:.1f} kg CO₂/year',
                'action': 'Schedule quarterly digital decluttering'
            })
        
        # Video calls recommendation
        if video_call_emissions > 10:
            recommendations.append({
                'icon': '📞',
                'title': 'Optimize Video Calls',
                'tip': 'Use audio-only when video isn\'t necessary, turn off camera during large meetings',
                'impact': f'Could save {video_call_emissions * 0.5:.1f} kg CO₂/year',
                'action': 'Default to audio calls for routine check-ins'
            })
        
        # Display recommendations
        for i, rec in enumerate(recommendations[:6]):
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, #667eea22 0%, #764ba222 100%); 
                        padding: 20px; border-radius: 12px; margin: 15px 0; 
                        border-left: 5px solid #1976D2;'>
                <h3>{rec['icon']} {rec['title']}</h3>
                <p style='font-size: 1.1rem; margin: 10px 0;'><strong>{rec['tip']}</strong></p>
                <p style='color: #2E7D32; font-weight: bold;'>💚 Impact: {rec['impact']}</p>
                <p style='color: #555;'>✅ Action: {rec['action']}</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Comparison section
        st.markdown("### 🌐 How Do You Compare?")
        
        avg_digital_footprint = 600  # Average person's digital footprint in kg CO2/year
        
        comparison_data = pd.DataFrame({
            'Category': ['Your Footprint', 'Average User', 'Minimal User', 'Heavy User'],
            'Emissions': [results['total'], avg_digital_footprint, 200, 1200],
            'Color': ['#4834DF', '#95A5A6', '#27AE60', '#E74C3C']
        })
        
        fig_comparison = go.Figure(data=[
            go.Bar(
                x=comparison_data['Category'],
                y=comparison_data['Emissions'],
                marker_color=comparison_data['Color'],
                text=comparison_data['Emissions'],
                texttemplate='%{text:.0f} kg',
                textposition='outside'
            )
        ])
        fig_comparison.update_layout(
            title='Your Digital Footprint vs Others (kg CO₂/year)',
            yaxis_title='kg CO₂',
            height=400,
            showlegend=False
        )
        st.plotly_chart(fig_comparison, use_container_width=True)
        
        # Impact equivalents
        st.markdown("### 🌱 Understanding Your Impact")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div class='metric-card'>
                <h3 style='color: #1976D2;'>🚗Transportation</h3>
                <p style='font-size: 1.5rem; font-weight: bold; color: #333;'>{results['total'] / 0.12:.0f} km</p>
                <p style='color: #555;'>Equivalent car kilometers driven</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class='metric-card'>
                <h3 style='color: #1976D2;'>💡 Energy</h3>
                <p style='font-size: 1.5rem; font-weight: bold; color: #333;'>{results['total'] / 0.92:.0f} kWh</p>
                <p style='color: #555;'>Equivalent electricity consumed</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class='metric-card'>
                <h3 style='color: #1976D2;'>🌳 Nature</h3>
                <p style='font-size: 1.5rem; font-weight: bold; color: #333;'>{results['total'] / 21:.1f} trees</p>
                <p style='color: #555;'>Trees needed for 1 year to offset</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("""
        ---
        ### 🎯 Take Action Today
        
        1. **Audit Your Usage** - Track your highest-impact activities
        2. **Set Goals** - Aim to reduce by 20% in the next 3 months
        3. **Make It Habit** - Implement 2-3 recommendations above
        4. **Spread Awareness** - Share this tool with friends and family
        5. **Offset** - Consider carbon offset programs for unavoidable emissions
        
        ---
        
        #### 📚 Learn More
        - Every hour of HD video streaming ≈ 36g CO₂
        - One AI image generation ≈ 150g CO₂ (like charging your phone ~19 times)
        - Cloud gaming uses 2-3x more energy than local gaming
        - The global internet uses ~1500 TWh annually (7% of global electricity)
        """)

# Sidebar
with st.sidebar:
    st.markdown("## 💻 About Digital Carbon")
    st.info("""
    Every digital action requires energy:
    - Data centers process your requests
    - Networks transmit your data
    - Devices consume electricity
    
    This all adds up to your **digital carbon footprint**.
    """)
    
    st.markdown("## 📊 Quick Stats")
    st.success("""
    🌍 **Global Internet**: ~1500 TWh/year
    
    📧 **One Email**: ~4g CO₂
    
    🎮 **Gaming Hour**: 40-120g CO₂
    
    🤖 **AI Image**: ~150g CO₂
    
    📹 **Hour HD Streaming**: ~36g CO₂
    
    ☁️ **Cloud Storage 1GB/month**: ~200g CO₂/year
    """)
    
    st.markdown("## 💡 Quick Tips")
    st.markdown("""
    - 📱 Use Wi-Fi over mobile data
    - 🎬 Download instead of streaming
    - 🌙 Use dark mode on OLED screens
    - ⚡ Enable power-saving modes
    - 🔌 Unplug chargers when not in use
    - 📊 Lower video quality settings
    - 🗂️ Clean up cloud storage regularly
    """)
    
    st.markdown("## 🌟 Carbon Offset Options")
    st.markdown("""
    Consider offsetting your digital footprint:
    - **Plant trees** through reforestation programs
    - **Renewable energy credits** (RECs)
    - **Carbon offset projects** (Gold Standard certified)
    - **Support green data centers**
    """)
    
    st.markdown("---")
    st.markdown("Made with 💚 for a sustainable digital future")
    st.markdown("*Emission factors based on research from Carbon Trust, IEA, and academic studies*")
    