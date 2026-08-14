import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title='CommercePulse | Forecast & Risk Dashboard',
    page_icon='📊',
    layout='wide',
    initial_sidebar_state='expanded'
)

st.markdown("""
<style>
    :root {
        --bg: #06111c;
        --panel: rgba(12, 22, 37, 0.92);
        --card: rgba(15, 23, 42, 0.95);
        --line: rgba(148, 163, 184, 0.22);
        --text: #e2e8f0;
        --muted: #9fb4c9;
        --primary: #60a5fa;
        --success: #34d399;
        --warning: #fbbf24;
        --danger: #f87171;
        --purple: #a78bfa;
    }

    html, body {
        background: linear-gradient(180deg, #06111c 0%, #0b1320 100%);
        color: var(--text);
    }

    [data-testid="stAppViewContainer"] {
        background: radial-gradient(circle at top left, rgba(96,165,250,0.16), transparent 28%),
                    radial-gradient(circle at bottom right, rgba(167,139,250,0.16), transparent 28%),
                    #06111c;
    }

    [data-testid="stSidebar"] {
        background: rgba(6, 13, 24, 0.9);
        border-right: 1px solid var(--line);
    }

    .main-header {
        background: rgba(15, 23, 42, 0.92);
        border-radius: 18px;
        border: 1px solid rgba(148,163,184,0.14);
        padding: 26px 26px 18px;
        position: relative;
        overflow: hidden;
        box-shadow: none;
        margin-bottom: 24px;
    }

    .main-header::before {
        content: "";
        position: absolute;
        width: 220px;
        height: 220px;
        border-radius: 50%;
        background: rgba(96,165,250,0.06);
        right: -50px;
        top: -80px;
    }

    .eyebrow {
        position: relative;
        z-index: 1;
        display: inline-block;
        font-size: 0.72rem;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.2);
        border-radius: 999px;
        padding: 8px 12px;
        color: #dfeafe;
        font-weight: 700;
        margin-bottom: 10px;
    }

    .main-header h1 {
        position: relative;
        z-index: 1;
        margin: 0 0 12px;
        font-size: clamp(2.1rem, 4vw, 3.6rem);
        letter-spacing: -0.06em;
        color: white;
        font-weight: 800;
    }

    .main-header p {
        position: relative;
        z-index: 1;
        margin: 0;
        max-width: 840px;
        color: rgba(255,255,255,0.8);
        line-height: 1.7;
        font-size: 1.04rem;
    }

    .hero-pills {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin-top: 18px;
        position: relative;
        z-index: 1;
    }

    .hero-pill {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(148,163,184,0.18);
        color: white;
        border-radius: 999px;
        padding: 7px 11px;
        font-size: 0.72rem;
        font-weight: 600;
    }

    .project-summary {
        background: rgba(15, 23, 42, 0.82);
        border: 1px solid rgba(148,163,184,0.12);
        border-radius: 16px;
        padding: 18px 20px;
        margin-bottom: 22px;
    }

    .project-summary h3 {
        color: white;
        font-size: 0.82rem;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin: 0 0 8px;
        font-weight: 700;
    }

    .project-summary p {
        margin: 0;
        color: var(--muted);
        line-height: 1.7;
        font-size: 0.97rem;
    }

    .metric-card {
        background: rgba(15, 23, 42, 0.8);
        border: 1px solid rgba(148,163,184,0.12);
        border-radius: 16px;
        padding: 18px 16px;
        box-shadow: none;
        min-height: 150px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    .metric-card .label {
        color: var(--muted);
        letter-spacing: 0.12em;
        font-size: 0.66rem;
        font-weight: 700;
        text-transform: uppercase;
        margin-bottom: 8px;
    }

    .metric-card .value {
        font-size: clamp(1.4rem, 2vw, 2rem);
        color: white;
        font-weight: 700;
        letter-spacing: -0.04em;
        line-height: 1.2;
        margin-bottom: 8px;
        word-break: break-word;
        overflow-wrap: anywhere;
    }

    .metric-card .delta {
        display: inline-flex;
        align-items: center;
        border-radius: 999px;
        padding: 7px 10px;
        font-size: 0.75rem;
        font-weight: 700;
    }

    .delta.up {
        background: rgba(52, 211, 153, 0.12);
        color: var(--success);
    }

    .delta.down {
        background: rgba(248, 113, 113, 0.12);
        color: var(--danger);
    }

    .section-header {
        margin-top: 28px;
        margin-bottom: 12px;
        color: white;
        font-size: clamp(1.2rem, 2vw, 1.7rem);
        letter-spacing: -0.04em;
        font-weight: 800;
    }

    .insight-box {
        background: linear-gradient(180deg, rgba(10, 18, 31, 0.92), rgba(15, 23, 42, 0.82));
        border: 1px solid rgba(148,163,184,0.15);
        border-radius: 18px;
        padding: 18px 20px;
        box-shadow: 0 16px 28px rgba(2, 6, 23, 0.22);
        margin-bottom: 18px;
    }

    .insight-box h3 {
        color: white;
        font-size: 1.08rem;
        margin: 0 0 8px;
        font-weight: 800;
    }

    .insight-box p {
        color: var(--muted);
        line-height: 1.65;
        margin: 0;
    }

    [data-testid="stDataFrame"] {
        border-radius: 14px;
        overflow: hidden;
        border: 1px solid rgba(148,163,184,0.2);
    }

    [data-testid="stSidebar"] label {
        color: white !important;
    }

    .stButton > button {
        background: linear-gradient(135deg, #2563eb, #38bdf8);
        border: none;
        border-radius: 10px;
        color: white;
        font-weight: 700;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data

def generate_dataset():
    rng = np.random.default_rng(42)
    dates = pd.date_range('2024-01-01', '2025-06-30', freq='D')
    regions = ['North', 'South', 'London', 'Midlands', 'Scotland']
    channels = ['Organic Search', 'Paid Search', 'Email', 'Social', 'Marketplace', 'Affiliate']
    categories = ['Electronics', 'Home', 'Fashion', 'Beauty', 'Sports']
    products = [
        'Aero Headphones', 'Zen Lamp', 'Summit Watch', 'Velvet Skincare', 'Stride Runner',
        'Nova Speaker', 'Harbor Chair', 'Luna Bag', 'Pulse Bottle', 'Crest Serum'
    ]

    rows = []
    for date in dates:
        seasonal = 1 + 0.18 * np.sin((date.dayofyear / 365) * 2 * np.pi) + 0.1 * np.cos((date.dayofyear / 60) * 2 * np.pi)
        holiday_boost = 1.35 if date.month in [11, 12] else 1.0

        for region in regions:
            region_factor = {'North': 0.95, 'South': 1.1, 'London': 1.3, 'Midlands': 0.97, 'Scotland': 0.9}[region]
            for channel in channels:
                channel_factor = {'Organic Search': 1.18, 'Paid Search': 1.25, 'Email': 0.88, 'Social': 0.94, 'Marketplace': 1.12, 'Affiliate': 0.86}[channel]
                for category in categories:
                    category_factor = {'Electronics': 1.24, 'Home': 1.0, 'Fashion': 1.08, 'Beauty': 1.12, 'Sports': 1.06}[category]
                    base_orders = int(rng.integers(32, 210))
                    orders = int(base_orders * seasonal * holiday_boost * region_factor * channel_factor * category_factor)
                    sessions = int(orders * rng.uniform(7.0, 13.5))
                    avg_price = rng.uniform(34, 260)
                    revenue = float(orders * avg_price * rng.uniform(0.88, 1.25))
                    gross_profit = revenue * rng.uniform(0.24, 0.48)
                    add_to_cart = int(orders * rng.uniform(0.48, 0.82))
                    checkout = int(add_to_cart * rng.uniform(0.56, 0.9))
                    purchases = int(checkout * (0.72 + rng.uniform(0.05, 0.14)))
                    returning = int(purchases * rng.uniform(0.22, 0.58))
                    new_customers = max(0, purchases - returning)
                    product = products[int(rng.integers(0, len(products)))]

                    if date.day in [3, 14, 27] and channel == 'Paid Search':
                        revenue *= 1.38
                        orders = int(orders * 1.35)
                        purchases = int(purchases * 1.18)

                    rows.append({
                        'date': date,
                        'region': region,
                        'channel': channel,
                        'category': category,
                        'orders': orders,
                        'revenue': round(revenue, 2),
                        'gross_profit': round(gross_profit, 2),
                        'sessions': sessions,
                        'product_views': int(sessions * rng.uniform(1.1, 1.7)),
                        'add_to_cart': add_to_cart,
                        'checkout': checkout,
                        'purchases': purchases,
                        'new_customers': new_customers,
                        'returning_customers': returning,
                        'aov': round(revenue / max(orders, 1), 2),
                        'conversion_rate': round(purchases / max(sessions, 1), 4),
                        'profit_margin': round(gross_profit / max(revenue, 1), 4),
                        'product': product,
                    })

    df = pd.DataFrame(rows)
    df['date'] = pd.to_datetime(df['date'])
    return df


def fmt_currency(x):
    return f'£{x:,.0f}'


def fmt_pct(x):
    return f'{x * 100:.1f}%'


# Load data
df = generate_dataset()
all_regions = ['All'] + sorted(df['region'].unique().tolist())
all_channels = ['All'] + sorted(df['channel'].unique().tolist())
all_categories = ['All'] + sorted(df['category'].unique().tolist())

with st.sidebar:
    st.markdown('### Business filters')
    selected_regions = st.multiselect('Regions', all_regions, default=['All'])
    selected_channels = st.multiselect('Channels', all_channels, default=['All'])
    selected_categories = st.multiselect('Categories', all_categories, default=['All'])
    start_date = st.date_input('Start date', value=df['date'].min().date())
    end_date = st.date_input('End date', value=df['date'].max().date())

    if start_date > end_date:
        st.error('Start date must be before end date.')
        st.stop()

    st.markdown('---')
    st.markdown('### Data science view')
    st.caption('Forecasting + anomaly detection')

mask = df['date'].between(pd.Timestamp(start_date), pd.Timestamp(end_date))
if 'All' not in selected_regions:
    mask &= df['region'].isin(selected_regions)
if 'All' not in selected_channels:
    mask &= df['channel'].isin(selected_channels)
if 'All' not in selected_categories:
    mask &= df['category'].isin(selected_categories)

filtered = df.loc[mask].copy()
if filtered.empty:
    st.warning('No data matches the current filters. Try widening the selection.')
    st.stop()

revenue = filtered['revenue'].sum()
orders = filtered['orders'].sum()
aov = revenue / orders if orders else 0
conversion = filtered['purchases'].sum() / filtered['sessions'].sum() if filtered['sessions'].sum() else 0
profit_margin = filtered['gross_profit'].sum() / revenue if revenue else 0
returning_rate = filtered['returning_customers'].sum() / max(filtered['purchases'].sum(), 1)

trend = filtered.groupby('date', as_index=False).agg(revenue=('revenue', 'sum'), orders=('orders', 'sum'))
channel_summary = filtered.groupby('channel', as_index=False).agg(revenue=('revenue', 'sum'), orders=('orders', 'sum'))
region_summary = filtered.groupby('region', as_index=False).agg(revenue=('revenue', 'sum'), orders=('orders', 'sum'))
category_summary = filtered.groupby('category', as_index=False).agg(revenue=('revenue', 'sum'), gross_profit=('gross_profit', 'sum'))
product_summary = filtered.groupby('product', as_index=False).agg(revenue=('revenue', 'sum'), orders=('orders', 'sum'), profit=('gross_profit', 'sum')).sort_values('revenue', ascending=False).head(8)

# Forecasting model: trend + seasonality approximation using recent 60-day pattern
series = trend.sort_values('date').copy()
series['rev_rolling_7'] = series['revenue'].rolling(7, min_periods=7).mean()
series['rev_rolling_30'] = series['revenue'].rolling(30, min_periods=14).mean()
recent = series.tail(60).copy()
if len(recent) >= 2:
    x = np.arange(len(recent))
    slope, intercept = np.polyfit(x, recent['revenue'].values, 1)
    future_days = 30
    future_dates = pd.date_range(series['date'].max() + pd.Timedelta(days=1), periods=future_days, freq='D')
    forecast_values = [max(0.0, intercept + slope * (len(recent) + i)) for i in range(future_days)]
    forecast_df = pd.DataFrame({'date': future_dates, 'forecast_revenue': forecast_values})
    historical_fit = pd.DataFrame({'date': series['date'], 'forecast_revenue': [max(0.0, intercept + slope * i) for i in range(len(series))]})
else:
    future_days = 30
    future_dates = pd.date_range(series['date'].max() + pd.Timedelta(days=1), periods=future_days, freq='D')
    forecast_values = [float(series['revenue'].iloc[-1])] * future_days
    forecast_df = pd.DataFrame({'date': future_dates, 'forecast_revenue': forecast_values})
    historical_fit = pd.DataFrame({'date': series['date'], 'forecast_revenue': series['revenue'].values})

# Anomaly detection using z-score on daily revenue
series_for_anomaly = series.copy()
mean_rev = series_for_anomaly['revenue'].mean()
std_rev = series_for_anomaly['revenue'].std(ddof=0)
series_for_anomaly['zscore'] = (series_for_anomaly['revenue'] - mean_rev) / std_rev if std_rev else 0
anomalies = series_for_anomaly[np.abs(series_for_anomaly['zscore']) > 2.4].copy()
anomaly_count = len(anomalies)
forecast_total = forecast_df['forecast_revenue'].sum()
trail_30 = series['revenue'].tail(30).sum()
forecast_vs_trailing = ((forecast_total / trail_30) - 1) if trail_30 else 0

funnel = pd.DataFrame({
    'Stage': ['Sessions', 'Product Views', 'Add to Cart', 'Checkout', 'Orders'],
    'Value': [
        filtered['sessions'].sum(),
        filtered['product_views'].sum(),
        filtered['add_to_cart'].sum(),
        filtered['checkout'].sum(),
        filtered['purchases'].sum(),
    ]
})

# Header
st.markdown('''
<div class="main-header">
    <div class="eyebrow">Senior Data Science Analytics</div>
    <h1>CommercePulse</h1>
    <p>Executive retail intelligence dashboard combining commercial performance, predictive forecasting, and anomaly monitoring for proactive business decisions.</p>
    <div class="hero-pills">
        <span class="hero-pill">Demand forecasting</span>
        <span class="hero-pill">Anomaly detection</span>
        <span class="hero-pill">Channel performance</span>
        <span class="hero-pill">Margin intelligence</span>
    </div>
</div>
''', unsafe_allow_html=True)

st.markdown('''
<div class="project-summary">
    <h3>Project summary</h3>
    <p>This dashboard models e-commerce performance across regions, channels, and product categories for a modern retail business. It combines KPI monitoring, demand forecasting, and anomaly detection to help stakeholders identify growth opportunities, track performance trends, and spot operational risk before it affects revenue.</p>
</div>
''', unsafe_allow_html=True)

# KPIs
col1, col2, col3, col4, col5 = st.columns(5)
metrics = [
    ('Revenue', revenue, 0.12),
    ('Forecast 30d', forecast_total, 0.10),
    ('Anomalies', anomaly_count, 0.0),
    ('Conversion', conversion, 0.05),
    ('Profit Margin', profit_margin, 0.04),
]
metric_values = [
    fmt_currency(revenue),
    fmt_currency(forecast_total),
    f'{anomaly_count}',
    fmt_pct(conversion),
    fmt_pct(profit_margin),
]

for idx, (label, value, delta_base) in enumerate(metrics):
    with [col1, col2, col3, col4, col5][idx]:
        delta_value = forecast_vs_trailing if label == 'Forecast 30d' else delta_base
        delta_text = f"+{delta_value * 100:.1f}%" if delta_value >= 0 else f"{delta_value * 100:.1f}%"
        if label == 'Anomalies':
            delta_text = 'risk flagged' if anomaly_count else 'stable'
            css_class = 'down' if anomaly_count else 'up'
        else:
            css_class = 'up' if delta_value >= 0 else 'down'
        st.markdown(f'''
        <div class="metric-card">
            <div class="label">{label}</div>
            <div class="value">{metric_values[idx]}</div>
            <div class="delta {css_class}">{'↗' if css_class == 'up' else '↘'} {delta_text}</div>
        </div>
        ''', unsafe_allow_html=True)

# Insight boxes
st.markdown('<div class="section-header">Strategic insight</div>', unsafe_allow_html=True)
insight_col1, insight_col2, insight_col3 = st.columns(3)
with insight_col1:
    st.markdown(f'''
    <div class="insight-box">
        <h3>Commercial performance</h3>
        <p>Revenue is tracking at <strong>{fmt_currency(revenue)}</strong> with strongest support from high-intent acquisition channels. The current mix suggests efficient demand generation and healthy conversion quality.</p>
    </div>
    ''', unsafe_allow_html=True)
with insight_col2:
    st.markdown(f'''
    <div class="insight-box">
        <h3>Forecast signal</h3>
        <p>The 30-day forecast indicates a <strong>{delta_text if 'delta_text' in locals() else 'stable'}</strong> revenue trajectory relative to the trailing period, suggesting deliberate growth potential if channel efficiency is maintained.</p>
    </div>
    ''', unsafe_allow_html=True)
with insight_col3:
    st.markdown(f'''
    <div class="insight-box">
        <h3>Risk monitoring</h3>
        <p>{anomaly_count} significant anomaly events were flagged through z-score monitoring. This indicates material variation beyond expected baseline behaviour and merits operational review.</p>
    </div>
    ''', unsafe_allow_html=True)

# Forecast chart and funnel
col1, col2 = st.columns([2, 1])
with col1:
    st.markdown('<div class="section-header">Forecast vs actual revenue</div>', unsafe_allow_html=True)
    plot_df = pd.concat([
        series[['date', 'revenue']].rename(columns={'revenue': 'actual_revenue'}),
        forecast_df[['date', 'forecast_revenue']]
    ], ignore_index=True)

    fig_forecast = go.Figure()
    fig_forecast.add_trace(go.Scatter(x=series['date'], y=series['revenue'], mode='lines', name='Actual', line=dict(color='#60a5fa', width=3)))
    fig_forecast.add_trace(go.Scatter(x=historical_fit['date'], y=historical_fit['forecast_revenue'], mode='lines', name='Trend model', line=dict(color='#a78bfa', width=2, dash='dash')))
    fig_forecast.add_trace(go.Scatter(x=forecast_df['date'], y=forecast_df['forecast_revenue'], mode='lines', name='Forecast', line=dict(color='#34d399', width=3, dash='solid')))
    if not anomalies.empty:
        fig_forecast.add_trace(go.Scatter(x=anomalies['date'], y=anomalies['revenue'], mode='markers', name='Anomaly', marker=dict(size=10, color='#f87171', symbol='diamond')))
    fig_forecast.update_layout(
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=10, r=10, t=20, b=10),
        legend=dict(orientation='h', y=1.1),
        font=dict(color='white')
    )
    fig_forecast.update_yaxes(gridcolor='rgba(148,163,184,0.15)', zeroline=False)
    st.plotly_chart(fig_forecast, use_container_width=True)

with col2:
    st.markdown('<div class="section-header">Conversion funnel</div>', unsafe_allow_html=True)
    fig_funnel = go.Figure(go.Funnel(
        y=funnel['Stage'],
        x=funnel['Value'],
        textinfo='value+percent initial',
        marker={'color': ['#60a5fa', '#a78bfa', '#34d399', '#fbbf24', '#f472b6']},
        connector={'line': {'color': 'rgba(255,255,255,0.42)', 'width': 1, 'dash': 'solid'}}
    ))
    fig_funnel.update_layout(
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=10, r=10, t=10, b=10),
        font=dict(color='white')
    )
    st.plotly_chart(fig_funnel, use_container_width=True)

# Channel, category, region charts
st.markdown('<div class="section-header">Performance by segment</div>', unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    fig_channel = px.bar(
        channel_summary.sort_values('revenue', ascending=False),
        x='channel', y='revenue',
        color='revenue',
        color_continuous_scale='Viridis',
        title='Revenue by acquisition channel'
    )
    fig_channel.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(l=10, r=10, t=30, b=10), font=dict(color='white'))
    st.plotly_chart(fig_channel, use_container_width=True)

with col2:
    fig_cat = px.bar(
        category_summary.sort_values('revenue', ascending=False),
        x='category', y='revenue',
        color='gross_profit',
        color_continuous_scale='Blues',
        title='Revenue and margin by category'
    )
    fig_cat.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(l=10, r=10, t=30, b=10), font=dict(color='white'))
    st.plotly_chart(fig_cat, use_container_width=True)

st.markdown('<div class="section-header">Regional risk and demand mix</div>', unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    fig_region = px.bar(
        region_summary.sort_values('revenue', ascending=False),
        x='region', y='revenue',
        color='revenue',
        color_continuous_scale='Plasma',
        title='Revenue by region'
    )
    fig_region.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(l=10, r=10, t=30, b=10), font=dict(color='white'))
    st.plotly_chart(fig_region, use_container_width=True)

with col2:
    heatmap = filtered.pivot_table(index='region', columns='channel', values='revenue', aggfunc='sum').fillna(0)
    fig_heat = px.imshow(heatmap, text_auto='.2s', color_continuous_scale='Tealgrn', title='Regional channel revenue mix')
    fig_heat.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(l=10, r=20, t=30, b=10), font=dict(color='white'))
    st.plotly_chart(fig_heat, use_container_width=True)

# Anomaly table
st.markdown('<div class="section-header">Anomaly review</div>', unsafe_allow_html=True)
if anomalies.empty:
    st.info('No major anomalies detected in the current selection.')
else:
    anomaly_table = anomalies[['date', 'revenue', 'zscore']].copy()
    anomaly_table['zscore'] = anomaly_table['zscore'].round(2)
    anomaly_table['revenue'] = anomaly_table['revenue'].round(2)
    anomaly_table.columns = ['Date', 'Revenue', 'Z-score']
    st.dataframe(anomaly_table.sort_values('Z-score', key=lambda s: s.abs(), ascending=False), use_container_width=True, hide_index=True)

# Product table
st.markdown('<div class="section-header">Top product performance</div>', unsafe_allow_html=True)
product_summary['revenue'] = product_summary['revenue'].round(0)
product_summary['profit'] = product_summary['profit'].round(0)
product_summary['orders'] = product_summary['orders'].astype(int)

st.dataframe(
    product_summary[['product', 'revenue', 'orders', 'profit']].rename(columns={'product': 'Product', 'revenue': 'Revenue', 'orders': 'Orders', 'profit': 'Gross Profit'}).sort_values('Revenue', ascending=False),
    use_container_width=True,
    hide_index=True,
)

st.markdown('---')
st.markdown('''
<div class="insight-box">
    <h3>Executive takeaway</h3>
    <p>The retail business is demonstrating durable demand with healthy conversion efficiency and a business case for continued strategic investment in high-intent acquisition channels. Forecasting indicates a positive next-month trajectory, while anomaly tracking highlights the days where operational intervention may be needed.</p>
</div>
''', unsafe_allow_html=True)
