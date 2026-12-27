import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, sosfiltfilt

st.set_page_config(page_title="DSP Simulator", layout="wide")

st.title("Digital Signal Processing Simulator")
st.write("Generate, Sample, Quantize and Filter Signals")

fs = st.slider("Sampling Frequency (Hz)", 100, 2000, 500)
f = st.slider("Signal Frequency (Hz)", 1, 100, 10)

t = np.linspace(0, 1, fs, endpoint=False)

signal_type = st.selectbox(
    "Select Signal", ["Sine", "Cosine", "Square"]
)

if signal_type == "Sine":
    x = np.sin(2 * np.pi * f * t)
elif signal_type == "Cosine":
    x = np.cos(2 * np.pi * f * t)
else:
    x = np.sign(np.sin(2 * np.pi * f * t))

st.subheader("1. Original Signal")
fig, ax = plt.subplots()
ax.plot(t, x)
ax.set_xlabel("Time (seconds)")
ax.set_ylabel("Amplitude")
ax.grid()
st.pyplot(fig)

st.subheader("2. Sampling")
step = max(1, fs // 50)
fig, ax = plt.subplots()
ax.plot(t, x, alpha=0.5)
ax.stem(t[::step], x[::step])
ax.grid()
st.pyplot(fig)

st.subheader("3. Quantization")
bits = st.slider("Quantization Bits", 2, 8, 4)
levels = 2 ** bits

xq = np.round((x + 1) * (levels - 1) / 2)
xq = xq * 2 / (levels - 1) - 1

fig, ax = plt.subplots()
ax.plot(t, x, label="Original")
ax.step(t, xq, label="Quantized")
ax.legend()
ax.grid()
st.pyplot(fig)

st.subheader("4. Digital Filtering")

filter_type = st.selectbox(
    "Filter Type", ["Low Pass", "High Pass"]
)

cutoff = st.slider("Cutoff Frequency (Hz)", 1, 100, 30)

if cutoff < fs / 2:
    if filter_type == "Low Pass":
        sos = butter(4, cutoff, btype="low",
                     fs=fs, output="sos")
    else:
        sos = butter(4, cutoff, btype="high",
                     fs=fs, output="sos")

    filtered = sosfiltfilt(sos, x)

    fig, ax = plt.subplots()
    ax.plot(t, x, label="Original")
    ax.plot(t, filtered, label="Filtered")
    ax.legend()
    ax.grid()
    st.pyplot(fig)

st.subheader("5. FFT Frequency Analysis")

fft = np.fft.rfft(x)
freq = np.fft.rfftfreq(len(x), 1/fs)

fig, ax = plt.subplots()
ax.plot(freq, np.abs(fft))
ax.set_xlabel("Frequency (Hz)")
ax.set_ylabel("Magnitude")
ax.grid()
st.pyplot(fig)

st.success("DSP Simulator is Running Successfully!")
# 6. Noise Addition and Removal

st.subheader("6. Noise Analysis")

noise_level = st.slider(
    "Noise Level",
    0.0, 1.0, 0.2
)

# Generate random noise
np.random.seed(42)
noise = noise_level * np.random.randn(len(x))

# Add noise to original signal
noisy_signal = x + noise

st.write("Noisy Signal")

fig, ax = plt.subplots()
ax.plot(t, noisy_signal, label="Noisy Signal")
ax.plot(t, x, label="Original Signal")
ax.legend()
ax.grid()
st.pyplot(fig)

# Remove noise using low pass filter
sos = butter(
    4, 30, btype="low",
    fs=fs, output="sos"
)

clean_signal = sosfiltfilt(sos, noisy_signal)

st.write("Filtered Signal")

fig, ax = plt.subplots()
ax.plot(t, noisy_signal, alpha=0.5,
        label="Noisy Signal")
ax.plot(t, clean_signal,
        label="Filtered Signal")
ax.legend()
ax.grid()
st.pyplot(fig)

# Calculate SNR
signal_power = np.mean(x**2)
noise_power = np.mean((noisy_signal - x)**2)

if noise_power > 0:
    snr = 10 * np.log10(signal_power / noise_power)
    st.metric("Signal to Noise Ratio (SNR)", f"{snr:.2f} dB")
    