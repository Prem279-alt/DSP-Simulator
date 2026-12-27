#  Digital Signal Processing (DSP) Simulator

An interactive **Digital Signal Processing Simulator** built using Python and Streamlit that allows users to generate, sample, quantize, and filter digital signals through an easy-to-use web interface.

The application provides a visual understanding of how digital signals behave at different sampling frequencies and quantization levels.

##  Live Demo

**Try the Application Here:**  
[Digital Signal Processing Simulator](https://prem279-alt-dsp-simulator-app-gr25n2.streamlit.app/)

## Project Overview

Digital Signal Processing (DSP) is an important concept in electronics, communication systems, and signal processing.

This project is designed to help students and beginners understand the fundamental concepts of DSP through interactive visualization.

Users can adjust different signal parameters and observe how changes affect the original and processed signals in real time.

## Features

- **Signal Generation:** Generate different types of signals.
- **Sampling:** Adjust the sampling frequency and visualize the sampled signal.
- **Quantization:** Change the number of quantization bits and observe quantization effects.
- **Signal Visualization:** Compare original and processed signals using graphs.
- **Interactive Controls:** Modify signal frequency and other parameters using sliders.
- **Signal Filtering:** Explore signal filtering operations.
- **Real-Time Visualization:** Observe changes in signal graphs when parameters are modified.

## ⚙️ How It Works

The simulator provides the following main operations:

### 1. Original Signal Generation

- Generates the original continuous-time signal.
- Allows users to select a signal type.
- Provides an interactive signal frequency control.

### 2. Sampling

- Converts the continuous-time signal into discrete samples.
- Allows users to adjust the sampling frequency.
- Helps visualize the effect of sampling on a signal.

### 3. Quantization

- Converts sampled signal amplitudes into discrete levels.
- Allows users to change quantization bits.
- Displays a comparison between the original and quantized signals.

### 4. Filtering

- Demonstrates signal filtering operations.
- Helps users understand how filtering affects signal behavior.

## 🖥️ Application Screenshots

### Main Dashboard

The dashboard provides interactive controls for sampling frequency, signal frequency, and signal selection.

### Original Signal

Displays the generated original signal in graphical form.

### Quantization Visualization

Compares the original signal with the quantized signal to demonstrate the effect of quantization bits.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Streamlit** – Interactive web application framework.
- **NumPy** – Numerical computations and signal processing.
- **Matplotlib** – Signal visualization and plotting.

*Note: Confirm the dependencies against your actual project files before publishing.*

##  Project Structure

```text
DSP-Simulator/
│
├── app.py
├── requirements.txt
├── README.md
└── ...
```

## 💻 Installation and Setup

Follow these steps to run the project locally.

**Step 1: Clone the Repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Navigate to the Project Folder**

```bash
cd DSP-Simulator
```

**Step 3: Install Dependencies**

```bash
pip install -r requirements.txt
```

**Step 4: Run the Application**

```bash
streamlit run app.py
```

**Step 5: Open in Browser**

The application will open at:

```text
https://prem279-alt-dsp-simulator-app-gr25n2.streamlit.app/

## Learning Outcomes

Through this project, users can understand:

- Fundamentals of Digital Signal Processing.
- Difference between continuous and discrete signals.
- Sampling frequency and its impact on signals.
- Quantization and quantization error.
- Signal visualization and analysis.
- Basic concepts of digital filtering.

##  Future Enhancements

- Add more signal types such as square, triangular, and sawtooth waves.
- Add Fourier Transform (FFT) visualization.
- Include Fast Fourier Transform analysis.
- Add different digital filter types.
- Provide downloadable signal data and graphs.
- Improve the user interface with additional interactive visualizations.



 Support

If you find this project useful for learning Digital Signal Processing, don't forget to give this repository a ⭐ on GitHub!

---

using Python and Streamlit
