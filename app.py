import streamlit as st
import plotly.graph_objects as pgo
from main import get_processed_data

# -------load data------------
# ----------------------------
@st.cache_data
def load_data(path):
    return get_processed_data(path)

data_path = "data/Afficionado-Coffee-Roasters.xlsx"
try:
    data = load_data(data_path)
except FileNotFoundError as e:
    st.error(e)
except Exception as e:
    st.error(e)

# --------page config---------
# ----------------------------
st.set_page_config(page_title="Coffee Sales Dashboard", page_icon="☕", layout="wide")

# ---------features lists-----
# ----------------------------
store_list = data["store_location"].unique().tolist()
day_of_week = data["day_of_week"].unique().tolist()

# --------helper func---------
# ----------------------------
def kpi_change(current_data, previous_data):
    if previous_data == 0:
        return 0, "●", "gray"
    
    kpi_change_percent = ((current_data - previous_data) / previous_data) * 100
    if kpi_change_percent > 0:
        icon = "▲"
        color = "green"
    elif kpi_change_percent < 0:
        icon = "▼"
        color = "red"
    else:
        icon = "●"
        color = "gray"
    return round(kpi_change_percent, 2), icon, color

# ----------CSS styling----------
# -------------------------------
st.markdown(
    """
<style>

/* -----sidebar--------
-------------------- */
section[data-testid="stSidebar"] {
    width: 260px !important;
    min-width: 260px !important;
    max-width: 260px !important;
}

/* -----select box-----
-------------------- */
div[data-baseweb="select"] {
    border: 1px solid #2d3b52;
    border-radius: 8px;
    min-height: 38px;
    margin-top: -30px
}

/*-----Selected value--- */
div[data-baseweb="select"] > div {

    color: grey;
    font-size: 13px;
}

/* -----Selected tags---- */
span[data-baseweb="tag"] {

    font-size: 10px !important;
    height: 20px !important;
}

/* -----slider--------
-------------------- */
.stSlider p {
    font-size: 11px !important;
    color: #67676b !important;
    font-weight: 600 !important;
}

/* -----radio--------
-------------------- */
.stRadio label p {
    font-size: 11px !important;
    font-weight: 600;
    color: #4789f5;
}
[data-baseweb="radio"] {
    align-items: center !important
}

/* -----body--------
-------------------- */
.block-container {
    padding-top: 1rem;
    padding-left: 1.5rem;
    padding-right: 1rem;
    margin-top:10px;
}

/* -----header--------
-------------------- */
.dashboard-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20px 8px;
    border-radius: 0px;
}

.header-left {
    display: flex;
    align-items: flex-start;
    gap: 10px;
}

.header-icon {
    font-size: 20px;
    color: grey;
    margin-top: 4px;
    margin-left:-10px
}

.header-title {
    color: #4c4c4d;
    font-size: 22px;
    font-weight: 700;
    margin-top: 0px;
    line-height: 1.1;
}

.header-subtitle {
    color: #58585c;
    font-size: 14px;
    margin-top: -2px;
}

/* -----KPI card--------
-------------------- */
.kpi-card {
    background: #1d263d;
    border-radius: 10px;
    border: 1px solid #2a3446;
    box-shadow: 0 4px 20px #121212;
    color: white;
    padding: 10px;
    margin-top: 0px;
    # margin-left: 10px;
}

.kpi-title {
    font-size: 13px;
    color: #d1d5db;
    margin-bottom: 10px;
    margin-top: -5px;
}

.kpi-value {
    font-size: 18px;
    font-weight: 600;
    line-height: 1;
}

.kpi-change {
    font-size: 14px;
    margin-top: 12px;
}

.icon-circle {
    width: 25px;
    height: 25px;
    border-radius: 50%;
    background: #146932;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    margin-left: auto;
}

[data-testid="stPlotlyChart"] {
    padding: 15px 10px 10px 10px ;
    background: #1d263d;
    border-radius: 10px;
    border: 1px solid #2a3446;
    box-shadow: 0 4px 20px #121212;
    overflow:hidden; 
}
</style>
""",
    unsafe_allow_html=True,
)

# -------sidebar-------
# ---------------------
with st.sidebar:

    # ---------header & sub-header---------
    col1, col2 = st.columns([1, 7])
    with col1:
        st.markdown(
            "<div style='font-size:35px;padding-top:0px;margin-left:0px;margin-top:-65px;'>☕</div>",
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            """
            <div style='font-size:15px;font-weight:700;margin-top:-60px;'>
            Afficionado Coffee Roasters
            </div>
            <div style='font-size:12px;font-weight:600;color:#545659;'>
            Analytics Dashboard
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ----------divider---------------
    st.markdown(
        """
        <hr style="
        height:.5px;
        border:none;
        background-color:grey;
        margin-top:-20px;
        margin-bottom:20px;
        opacity:.5
        ">
        """,
        unsafe_allow_html=True,
    )

    # ---------store filter------------
    st.markdown(
        """ 
        <div style='font-size:12px;font-weight:600;color:grey;margin-top:-20px;'>
                FILTERS
        </div>   
        <div style='font-size:12px;font-weight:500;margin-top:10px;margin-bottom:10px;'>
                Store  Location
        </div>         
        """,
        unsafe_allow_html=True,
    )

    selected_locations = st.multiselect("", store_list, placeholder="All Stores")
    if not selected_locations:
        filtered_store_location = store_list
    else:
        filtered_store_location = selected_locations

    # ----------day filter-----------
    st.markdown(
        """
        <div style='font-size:12px;font-weight:500;margin-top:0px;margin-bottom:15px;'>
                Select  Day(s)
        </div>         
        """,
        unsafe_allow_html=True,
    )

    seleted_day = st.multiselect("", day_of_week, placeholder="All Days")
    if not seleted_day:
        filtered_day = day_of_week
    else:
        filtered_day = seleted_day

    # ----------hour slider----------
    st.markdown(
        """
        <div style='font-size:12px;font-weight:500;margin-top:0px;'>
                Hour Range
        </div>         
        """,
        unsafe_allow_html=True,
    )

    hour_range = st.sidebar.slider(
        "", min_value=0, max_value=23, value=(6, 21), format="%d:00"
    )
    start_hour, end_hour = hour_range

    # ---------mmetric toggle----------
    st.markdown(
        """
        <div style='font-size:12px;font-weight:500;margin-top:0px;'>
                Metric
        </div>         
    """,
        unsafe_allow_html=True,
    )

    selected_radio_option = st.radio(
        "", ["Revenue", "Quantity(s)"], horizontal=True, label_visibility="collapsed"
    )
    if selected_radio_option == "Revenue":
        value_col = "revenue"
    else:
        value_col = "transaction_qty"

# ------------filter data------------
# -----------------------------------
filtered_data = data[
    (data["store_location"].isin(filtered_store_location))
    & (data["day_of_week"].isin(filtered_day))
    & (data["hour"] >= start_hour)
    & (data["hour"] <= end_hour)
]

# -------------KPI calculation----------
# --------------------------------------
total_revenue = round(filtered_data["revenue"].sum(), 2)
total_transactions = filtered_data["transaction_id"].count()
total_quantity = filtered_data["transaction_qty"].sum()
avg_order_value = (
    round(total_revenue / total_quantity, 2)
    if total_quantity else 0
)

# -----------Monthly groupby calulation----------
month_group = filtered_data.groupby("month", sort=False)

monthly_revenue = month_group["revenue"].sum()
monthly_transactions = month_group["transaction_id"].count()
monthly_quantity = month_group["transaction_qty"].sum()

monthly_start_date = month_group["transaction_date"].min()
monthly_end_date = month_group["transaction_date"].max()

if len(monthly_revenue) >= 2:
    last_month_revenue = monthly_revenue.iloc[-1]
    second_last_month_revenue = monthly_revenue.iloc[-2]

    l_mon_tran_count = monthly_transactions.iloc[-1]
    sec_l_mon_tran_count = monthly_transactions.iloc[-2]

    l_mon_qty = monthly_quantity.iloc[-1]
    sec_l_mon_qty = monthly_quantity.iloc[-2]

    second_last_month_s_date = monthly_start_date.iloc[-2]
    second_last_month_e_date = monthly_end_date.iloc[-2]

else:
    last_month_revenue = monthly_revenue.iloc[-1]
    second_last_month_revenue = 0

    l_mon_tran_count = monthly_transactions.iloc[-1]
    sec_l_mon_tran_count = 0

    l_mon_qty = monthly_quantity.iloc[-1]
    sec_l_mon_qty = 0

    second_last_month_s_date = monthly_start_date.iloc[-1]
    second_last_month_e_date = monthly_end_date.iloc[-1]

# ----------Monthly Avg Order Value---------
l_mon_avg_order_val = round(last_month_revenue / l_mon_qty, 2) if l_mon_qty else 0

sec_l_mon_avg_order_val = (
    round(second_last_month_revenue / sec_l_mon_qty, 2)
    if sec_l_mon_qty else 0
)

formatted_s_date = second_last_month_s_date.strftime("%b %d")
formatted_e_date = second_last_month_e_date.strftime("%b %d")

# --------header selection------
# ------------------------------
st.markdown(
    """
<div class="dashboard-header">
    <div class="header-left">
        <div class="header-icon">
            📈
        </div>
        <div>
            <div class="header-title">
                Coffee Sales Dashboard
            </div>
            <div class="header-subtitle">
                Track performance, analyze trends.
            </div>
        </div>
    </div>
</div>
""",
    unsafe_allow_html=True,
)
# --------KPI cards-------
# ------------------------
col1, col2, col3, col4 = st.columns(4)
# ----------KPI 1----------
with col1:
    kpi_change_val, icon, color = kpi_change(
        last_month_revenue, second_last_month_revenue
    )

    st.markdown(
        f"""
    <div class="kpi-card">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <div class="kpi-title">
                    Total Revenue
                </div>
                <div class="kpi-value">
                    $ {total_revenue}
                </div>
                <div class="kpi-change">
                    <span style="margin-right:10px;color:{color}">
                    {icon} {kpi_change_val}%
                    </span>
                    <span style="color:grey;">
                    vs {formatted_s_date} - {formatted_e_date}
                    </span>
                </div>
            </div>
            <div class="icon-circle">
                💲
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

# ----------KPI 2----------
with col2:

    kpi_change_val, icon, color = kpi_change(l_mon_tran_count, sec_l_mon_tran_count)

    st.markdown(
        f"""
    <div class="kpi-card">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <div class="kpi-title">
                    Total Transactions
                </div>
                <div class="kpi-value">
                    {total_transactions}
                </div>
                <div class="kpi-change">
                    <span style="margin-right:10px;color:{color}">
                    {icon} {kpi_change_val}%
                    </span>
                    <span style="color:grey;">
                    vs {formatted_s_date} - {formatted_e_date}
                    </span>
                </div>
            </div>
            <div class="icon-circle" style="background:#3955a3;">
                💰
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

# ----------KPI 3----------
with col3:

    kpi_change_val, icon, color = kpi_change(l_mon_qty, sec_l_mon_qty)

    st.markdown(
        f"""
    <div class="kpi-card">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <div class="kpi-title">
                    Total Quantity
                </div>
                <div class="kpi-value">
                    {total_quantity}
                </div>
                <div class="kpi-change">
                    <span style="margin-right:10px;color:{color}">
                    {icon} {kpi_change_val}%
                    </span>
                    <span style="color:grey;">
                    vs {formatted_s_date} - {formatted_e_date}
                    </span>
                </div>
            </div>
            <div class="icon-circle" style="background:#661c7a;">
                ☕
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

# ----------KPI 4----------
with col4:

    kpi_change_val, icon, color = kpi_change(
        l_mon_avg_order_val, sec_l_mon_avg_order_val
    )
    st.markdown(
        f"""
    <div class="kpi-card">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <div class="kpi-title">
                    Average Order Value
                </div>
                <div class="kpi-value">
                    $ {avg_order_value}
                </div>
                <div class="kpi-change">
                    <span style="margin-right:10px;color:{color}">
                    {icon} {kpi_change_val}%
                    </span>
                    <span style="color:grey;">
                    vs {formatted_s_date} - {formatted_e_date}
                    </span>
                </div>
            </div>
            <div class="icon-circle" style="background:#b38220;">
                🏷
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

# -------chart first row------
# ----------------------------
row1_col1,row1_col2=st.columns(2)

# ----------LINE CHART----------
trend_df = filtered_data.groupby("month",as_index=False,sort=False)[value_col].sum()

if value_col=="revenue":
    legend_title=value_col
else:
    legend_title="quantity"

with row1_col1:
    st.markdown("<div style='margin-top: 20px;'></div>", unsafe_allow_html=True)
    fig =pgo.Figure()
    fig.add_trace(
        pgo.Scatter(
            x=trend_df['month'],
            y=trend_df[value_col],
            mode="lines+markers",
            line=dict(
                color="#2781F0",
                width=2.5,
                shape="spline"
            ),
            marker=dict(
                size=6,
                color="white",
                line=dict(
                    color="#7B8085",
                    width=3
                )
            ),
            
            # area fill
            fill="tozeroy",
            fillcolor='rgba(59, 130, 246, 0.15)',
        )
    )
    fig.update_layout(
        title=dict(
            text="Sales Trend Over Time",
            font=dict(
                color="#d1d5db", 
                size=16,
            )
        ),
        showlegend=True,
        legend=dict(
            title=legend_title,          
            orientation="v",           
            x=.9,                         
            y=1.25,
            xanchor="right",
            yanchor="top"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=40, t=0, b=60),
        height=230,
        xaxis=dict(
            tickfont=dict(size=11,color="white"),
            tickangle=-25,
        ),
        yaxis=dict(
            gridcolor="rgba(255,255,255,0.1)",
            tickprefix="$" if value_col=="revenue" else "",
            tickfont=dict(color="white"),
        ),
    )
    
    st.plotly_chart(fig,use_container_width=True,key='sales trend over time')

# -------------bar chart----------
day_of_week_df = filtered_data.groupby("day_of_week",as_index=False,sort=False)[value_col].sum()

if value_col == "revenue":
    day_of_week_df["formatted_text"] = day_of_week_df[value_col].apply(
        lambda v: f"$ {round(v/1000, 1)}k" if v >= 1000 else f"{v}"
    )
else:
    day_of_week_df["formatted_text"] = day_of_week_df[value_col].apply(
        lambda v: f"{round(v/1000, 1)}k" if v >= 1000 else f"{v}"
    )

with row1_col2:
    st.markdown("<div style='margin-top: 20px;'></div>", unsafe_allow_html=True)
    fig =pgo.Figure()
    fig.add_trace(
        pgo.Bar(
            x=day_of_week_df['day_of_week'],
            y=day_of_week_df[value_col],

            width=.4,
            text=day_of_week_df['formatted_text'],
            textposition="outside",
            textfont=dict(
                color="#b3b3ba",
            #     size=11,
                weight="bold"
            ),
            marker=dict(color=day_of_week_df[value_col],           
            colorscale=[
                [0.0, "rgba(59, 130, 246, 0.2)"],  
                [1.0, "rgba(246, 162, 59, 1.0)"]   
                ],
                showscale=False,              
            )
        )
    )
    fig.update_layout(
        title=dict(
            text="Day Of Week Performance",
            font=dict(
                color="#d1d5db", 
                size=15,
            )
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0, r=40, t=30, b=60),
        height=230,
        xaxis=dict(
            tickfont=dict(size=11,color="white"),
            tickangle=-25,
        ),
        yaxis=dict(
            title=dict(text="revenue" if value_col=="revenue" else "quantity",
                font=dict(
                    color="#989692",
                    size=11
                ),
            ),
            gridcolor="rgba(255,255,255,0.1)",
            tickprefix="$" if value_col=="revenue" else "",
            tickfont=dict(color="white"),
        ),
    )
    
    st.plotly_chart(fig,use_container_width=True,key='weekdays performance') 

# -------second row chart------
# ----------------------------
row2_col1,row2_col2=st.columns(2)   

# ----------heatmap chart---------
heatmap_df = (
    filtered_data
    .groupby(["day_of_week", "hour"], as_index=False)[value_col]
    .sum()
)
pivot_df = (
    heatmap_df
    .pivot(index="day_of_week", columns="hour", values=value_col)
    .fillna(0)
)

with row2_col1:
    fig =pgo.Figure()
    fig.add_trace(
        pgo.Heatmap(
            z=pivot_df.values,
            x=pivot_df.columns,
            y=pivot_df.index,
            showscale=False,
            hovertemplate=
            ("<b>%{y}</b><br>" +
            "Hour: %{x}:00<br>" +
            "Revenue: $%{z:,.0f}" +
            "<extra></extra>")if value_col=='revenue' 
            else ("<b>%{y}</b><br>" +
            "Hour: %{x}:00<br>" +
            "quantity: %{z:,.0f}" +
            "<extra></extra>")         
        )
    )
    fig.update_layout(
        title=dict(
            text="Hourly Demand Heatmap",
            font=dict(
                color="#d1d5db",
                size=16,
            )
        ),
        
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=40, t=30, b=50),
        height=270,
        xaxis=dict(
            title="Hour",
            tickfont=dict(size=11,color="white"),
            tickmode="linear"
        ),
        yaxis=dict(
            tickfont=dict(color="white"),
        ),   
    )
    st.plotly_chart(fig,use_container_width=True,key='hourly demand heatmap') 

# -------store location sale comparison------
store_sale_df = filtered_data.groupby(
    "store_location"
)[["revenue", "transaction_qty"]].sum().reset_index()

with row2_col2:
    fig =pgo.Figure()
    fig.add_trace(
        pgo.Bar(
            x=store_sale_df['store_location'],
            y=store_sale_df['revenue'],
            hovertemplate=
            ("revenue, <b>%{y}</b><br>" +
            "<extra></extra>"),
            width=.4,
            text=(store_sale_df['revenue'].apply(lambda v: f"$ {round(v/1000, 1)}k" if v >= 1000 else f"{v}")),
            textposition="auto",
            marker=dict(color="blue"),           
        )
    )
    fig.add_trace(
        pgo.Scatter(
            x=store_sale_df['store_location'],
            y=store_sale_df['transaction_qty'],
            yaxis="y2",
            text=(store_sale_df['transaction_qty'].apply(lambda v: f"{round(v/1000, 2)}k" if v >= 1000 else f"{v}")),
            textposition="top center",
            textfont=dict(
                color="#0acc3e",
                size=10,
                weight="bold"
            ),
            hovertemplate=
            ("quantity, <b>%{y}</b><br>" +
            "<extra></extra>"),
            # line type
            mode="lines + text",
            # line style
            line=dict(
                color="#A9750D",
                width=2.5,
            )    
        ),
    )
    fig.update_layout(
        title=dict(
            text="Sales Comparison By Store Location",
            font=dict(
                color="#d1d5db",  # Sets the text color (e.g., Pure White)
                size=15,
            )
        ),
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=60, t=30, b=60),
        height=270,
        xaxis=dict(
            tickfont=dict(size=11,color="white"),
            # tickangle=-25,
        ),
        yaxis=dict(
            gridcolor="rgba(255,255,255,0.1)",
            # tickprefix="$",
            tickfont=dict(color="white"),
        ),
        yaxis2=dict(
            overlaying="y",
            side="right",
            showgrid=False,
            # gridcolor="rgba(255,255,255,0.1)",
            # tickprefix="" if value_col=="revenue" else "",
            tickfont=dict(color="#0acc3e"),
        ),
    )
    st.plotly_chart(fig,use_container_width=True,key="stores sales")