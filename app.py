import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Law of Large Numbers – Interactive Demo",
    layout="centered"
)

# --------------------------------------------------
# Title
# --------------------------------------------------
st.title("Law of Large Numbers – Interactive Demonstration")

# --------------------------------------------------
# Sidebar Controls
# --------------------------------------------------
st.sidebar.header("Simulation Parameters")

distribution = st.sidebar.selectbox(
    "Distribution",
    ["Normal", "Exponential"]
)

sample_size = st.sidebar.slider(
    "Sample Size (n)",
    min_value=10,
    max_value=5000,
    value=500,
    step=10
)

random_seed = st.sidebar.number_input(
    "Random Seed",
    value=42
)

# --------------------------------------------------
# Generate Samples
# --------------------------------------------------
np.random.seed(random_seed)

if distribution == "Normal":
    true_mean = 0
    samples = np.random.normal(loc=0, scale=1, size=sample_size)
else:
    true_mean = 1
    samples = np.random.exponential(scale=1, size=sample_size)

# --------------------------------------------------
# Compute Cumulative Mean
# --------------------------------------------------
cumulative_mean = np.cumsum(samples) / np.arange(1, sample_size + 1)

# --------------------------------------------------
# Header Section (Description + Metric)
# --------------------------------------------------
col1, col2 = st.columns([2, 1])

with col1:
    st.write(
        """
        This dashboard demonstrates the **Law of Large Numbers (LLN)** —
        as the number of observations increases, the sample mean converges
        to the true population mean.
        """
    )

with col2:
    st.metric(
        label="Current Sample Mean",
        value=round(cumulative_mean[-1], 4)
    )

# --------------------------------------------------
# Plot 1: Distribution of Samples
# --------------------------------------------------
fig1, ax1 = plt.subplots(figsize=(7, 4))

ax1.hist(
    samples,
    bins=30,
    alpha=0.5,
    edgecolor="black"
)

ax1.axvline(
    true_mean,
    color="red",
    linestyle="--",
    linewidth=2,
    label="True Mean"
)

ax1.set_title("Distribution of Random Samples", fontsize=12)
ax1.set_xlabel("Value")
ax1.set_ylabel("Frequency")
ax1.legend()

ax1.text(
    0.5,
    -0.25,
    "Histogram reflects randomness; convergence is observed in the mean",
    ha="center",
    transform=ax1.transAxes,
    fontsize=9,
    color="gray"
)

st.pyplot(fig1)

# --------------------------------------------------
# Plot 2: Mean Convergence with Confidence Band
# --------------------------------------------------
running_std_error = [
    np.std(samples[:i]) / np.sqrt(i)
    for i in range(1, sample_size + 1)
]

fig2, ax2 = plt.subplots(figsize=(8, 4))

ax2.plot(
    cumulative_mean,
    linewidth=2.5,
    label="Sample Mean"
)

ax2.axhline(
    true_mean,
    color="red",
    linestyle="--",
    linewidth=2,
    label="True Mean"
)

ax2.fill_between(
    range(1, sample_size + 1),
    cumulative_mean - np.array(running_std_error),
    cumulative_mean + np.array(running_std_error),
    alpha=0.15,
    label="Approx. Standard Error"
)

ax2.set_title("Convergence of Sample Mean", fontsize=12)
ax2.set_xlabel("Number of Samples")
ax2.set_ylabel("Mean Value")
ax2.legend()

st.pyplot(fig2)

# --------------------------------------------------
# Statistical Interpretation
# --------------------------------------------------
st.markdown(
    """
    ### Statistical Interpretation

    At small sample sizes, the sample mean fluctuates significantly due to randomness.
    As the number of observations increases, these fluctuations diminish and the
    sample mean stabilizes around the true population mean.

    This behavior illustrates the **Law of Large Numbers**, which is foundational
    to statistical inference and empirical analysis.
    """
)

# --------------------------------------------------
# Business Interpretation
# --------------------------------------------------
st.markdown(
    """
    ### Business Interpretation

    In analytics workflows such as revenue per user, CPM, or CTR estimation:

    - **Small samples → noisy, unstable metrics**
    - **Larger samples → reliable, decision-grade estimates**
    - **Early over-interpretation increases business risk**

    The Law of Large Numbers explains why scale and patience are critical
    for experimentation, forecasting, and performance evaluation.
    """
)

# --------------------------------------------------
# Key Takeaway
# --------------------------------------------------
st.info(
    "📌 **Key Takeaway:** Metric stability improves with scale. "
    "Early fluctuations are expected and should not drive high-stakes decisions."
)
