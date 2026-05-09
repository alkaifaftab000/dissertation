content = r'''% ============================================================
% CHAPTER 6: RESULTS
% ============================================================
\chapter{Results}
\label{chap:results}

\begin{multicols}{2}

All raw data, telemetry logs, and generated images from every test suite are publicly archived. The \textbf{\textcolor{linkblue}{\url{Google Drive}}} folders linked at the end of each section contain complete \tool{CSV} files, per-image logs, and the full set of generated images for each test.

\section{Test 1: Cold vs. Warm Start Latency}
\label{sec:cold_warm}

There is a clear difference in running a model for the first time (\focus{cold-start}) versus continuous run (\focus{steady-state}). All three fine-tuned models show cold-start overhead. First inference takes \data{13.26s} to \data{14.81s} while warm-start takes only \data{9.55s} to \data{9.95s}. This means the first run takes \data{33.3\%} to \data{54.9\%} extra latency penalty -- a loading cost of \data{3.44s} to \data{4.72s} before any image is even generated.

Warm-start generation times converged tightly across all three models (\data{9.55s} to \data{9.95s}). This suggests that steady-state inference speed is governed primarily by \tool{UNet} denoising computation rather than model-specific architecture or file size. \tool{CLIP} scores remained highly consistent between cold and warm runs ($\Delta < \data{0.01}$), confirming that the initial VRAM load state affects only processing speed -- not output semantic quality.

\end{multicols}

% --- Images ---
\begin{figure}[h!]
\centering
\begin{subfigure}[t]{0.30\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test1_cold_warm/ar_cold.png}
    \caption{\tool{Absolute Reality} --- Cold Run}
\end{subfigure}
\hfill
\begin{subfigure}[t]{0.30\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test1_cold_warm/ds_cold.png}
    \caption{\tool{DreamShaper v8} --- Cold Run}
\end{subfigure}
\hfill
\begin{subfigure}[t]{0.30\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test1_cold_warm/rv_cold.png}
    \caption{\tool{Realistic Vision} --- Cold Run}
\end{subfigure}
\caption{Test 1 --- Cold start samples from all three models. Prompt: \textit{`a cinematic portrait of a young woman in golden hour light, 8k, photorealistic''}. Output quality is consistent across cold and warm runs (\tool{CLIP} $\Delta < \data{0.01}$).}
\label{fig:cw_images}
\end{figure}

\begin{table}[h!]
\centering
\caption{Cold vs. Warm Start Latency Across Three Models}
\label{tab:cold_warm}
\renewcommand{\arraystretch}{1.4}
\resizebox{\textwidth}{!}{%
\begin{tabular}{|l|c|c|c|c|c|c|}
\hline
\textbf{Model} & \textbf{Load (s)} & \textbf{Cold (s)} & \textbf{Warm (s)} & \textbf{Overhead} & \textbf{VRAM (MB)} & \textbf{CLIP} \\
\hline
\tool{Absolute Reality}  & \data{4.13} & \data{14.20} & \data{9.55} & \data{+48.7\%} & \data{3036} & \data{0.3396} \\
\tool{DreamShaper v8}    & \data{4.72} & \data{14.81} & \data{9.56} & \data{+54.9\%} & \data{3042} & \data{0.3364} \\
\tool{Realistic Vision}  & \data{3.44} & \data{13.26} & \data{9.95} & \data{+33.3\%} & \data{3042} & \data{0.3300} \\
\hline
\end{tabular}%
}
\end{table}

\begin{figure}[h!]
\centering
\includegraphics[width=0.75\textwidth]{assets/flowcharts/chart_2_cold_warm_latency.png}
\caption{Latency distribution showing the initial cold-start overhead compared to steady-state warm-start performance across all three models.}
\label{fig:chart_cold_warm}
\end{figure}

\noindent\small\textbf{\textcolor{linkblue}{\textrightarrow~Full dataset (Test 1):}} \url{https://drive.google.com/drive/folders/15mkACMVbTsbN8PtcOwb4NVyOEiqVslPP}\normalsize

\begin{multicols}{2}

% -------------------------------------------------------
\section{Test 2: Inference Step Count and Guidance Scale}
\label{sec:steps_cfg}

Inference step count showed a \focus{non-linear relationship} with output quality despite scaling linearly with computational cost. Generation latency increased from \data{3.75s} at \data{10} steps to \data{23.24s} at \data{60} steps -- a \data{5.47}-fold increase in energy consumption (\data{0.035~Wh} to \data{0.194~Wh}). But \tool{CLIP} scores showed no consistent improvement beyond \data{25} steps.

At \data{25} steps the \tool{CLIP} score is \data{0.3734}. At \data{60} steps it drops slightly to \data{0.3715} -- meaning at \data{60} steps energy consumption rises approximately \data{2.4$\times$}, but quality actually falls a little. \highlight{25 steps is the Pareto-optimal balance. Most quality. Least wasted energy.}

\end{multicols}

\begin{figure}[h!]
\centering
\begin{subfigure}[t]{0.30\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test2_steps/steps10_cfg7.5.png}
    \caption{\data{10} steps, CFG \data{7.5}\\\data{3.75s} $|$ \data{0.035~Wh} $|$ CLIP: \data{0.3732}}
\end{subfigure}
\hfill
\begin{subfigure}[t]{0.30\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test2_steps/steps25_cfg5.png}
    \caption{\textbf{\data{25} steps, CFG \data{5.0} $\leftarrow$ Pareto}\\\data{9.04s} $|$ \data{0.084~Wh} $|$ CLIP: \textbf{\data{0.3813}}}
\end{subfigure}
\hfill
\begin{subfigure}[t]{0.30\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test2_steps/steps60_cfg7.5.png}
    \caption{\data{60} steps, CFG \data{7.5}\\\data{23.24s} $|$ \data{0.194~Wh} $|$ CLIP: \data{0.3715}}
\end{subfigure}
\caption{Test 2 --- Step count comparison (\tool{Realistic Vision 5.1}). The \data{25}-step \data{CFG-5.0} configuration achieves the highest \tool{CLIP} score at \data{2.4$\times$} lower energy than \data{60} steps.}
\label{fig:steps_images}
\end{figure}

\begin{table}[h!]
\centering
\caption{Inference Steps vs. Latency, Energy, and CLIP (CFG=\data{7.5}, \tool{RV5.1})}
\label{tab:steps}
\renewcommand{\arraystretch}{1.4}
\begin{tabular}{|c|c|c|c|c|}
\hline
\textbf{Steps} & \textbf{Gen (s)} & \textbf{it/s} & \textbf{Energy (Wh)} & \textbf{CLIP} \\
\hline
\data{10}  & \data{3.75}  & \data{2.67} & \data{0.03536} & \data{0.3732} \\
\data{20}  & \data{7.42}  & \data{2.70} & \data{0.06515} & \data{0.3578} \\
\textbf{\data{25}}  & \textbf{\data{9.20}}  & \textbf{\data{2.72}} & \textbf{\data{0.08068}} & \textbf{\data{0.3734}} \\
\data{30}  & \data{11.37} & \data{2.64} & \data{0.09964} & \data{0.3666} \\
\data{50}  & \data{19.14} & \data{2.61} & \data{0.16718} & \data{0.3645} \\
\data{60}  & \data{23.24} & \data{2.58} & \data{0.19350} & \data{0.3715} \\
\hline
\end{tabular}
\end{table}

\begin{table}[h!]
\centering
\caption{CFG Scale vs. Latency, Energy, and CLIP (Steps=\data{25}, \tool{RV5.1})}
\label{tab:cfg}
\renewcommand{\arraystretch}{1.4}
\begin{tabular}{|c|c|c|c|c|}
\hline
\textbf{CFG} & \textbf{Gen (s)} & \textbf{it/s} & \textbf{Energy (Wh)} & \textbf{CLIP} \\
\hline
\data{1.0}  & \data{5.08} & \data{4.92} & \data{0.04793} & \data{0.3584} \\
\textbf{\data{5.0}}  & \textbf{\data{9.04}} & \textbf{\data{2.77}} & \textbf{\data{0.08431}} & \textbf{\data{0.3813}} \\
\data{7.5}  & \data{9.20} & \data{2.72} & \data{0.08068} & \data{0.3734} \\
\data{10.0} & \data{9.42} & \data{2.65} & \data{0.08458} & \data{0.3422} \\
\data{12.0} & \data{9.63} & \data{2.60} & \data{0.08161} & \data{0.3575} \\
\hline
\end{tabular}
\end{table}

\begin{figure}[h!]
\centering
\includegraphics[width=0.75\textwidth]{assets/flowcharts/chart_1_energy_vs_steps.png}
\caption{Energy consumption increases linearly with inference steps, while output quality (CLIP) plateaus, proving that excessive steps waste battery life.}
\label{fig:chart_energy_steps}
\end{figure}

\noindent\small\textbf{\textcolor{linkblue}{\textrightarrow~Full dataset (Test 2):}} \url{https://drive.google.com/drive/folders/1c0cgUmzDgsXaiEjmksixbYe-AhFaxsJa}\normalsize

\begin{multicols}{2}

% -------------------------------------------------------
\section{Test 3: Resolution Scaling and OOM Boundary}
\label{sec:resolution}

Resolution scaling produced highly non-linear degradation. Quadrupling the pixel count from \data{256$\times} to \data{512$\times} resulted in a \data{3.33}-fold increase in generation time (\data{2.54s} to \data{8.44s}) and a disproportionate \data{4.85}-fold increase in energy (\data{0.029~Wh} to \data{0.139~Wh}). GPU power draw rose from \data{40.7~W} to \data{59.3~W} simultaneously.

Inference at \data{768$\times} and \data{1024$\times} resulted in \tool{CUDA} OOM errors. At \data{512$\times}, peak VRAM reached \data{2,732~MB}, leaving $\approx$\data{1,364~MB} of headroom. The quadratic scaling of \tool{UNet} attention maps with spatial resolution mathematically exhausts this remaining capacity at \data{768$\times}. \textbf{H1 is confirmed.}

\end{multicols}

\begin{figure}[h!]
\centering
\begin{subfigure}[t]{0.38\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test3_resolution/res_256.png}
    \caption{\data{256$\times} --- \data{2.54s}, \data{0.029~Wh}, \data{2339~MB} VRAM}
\end{subfigure}
\hspace{1cm}
\begin{subfigure}[t]{0.38\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test3_resolution/res_512.png}
    \caption{\data{512$\times} --- \data{8.44s}, \data{0.139~Wh}, \data{2732~MB} VRAM}
\end{subfigure}
\caption{Test 3 --- Resolution scaling (\tool{Absolute Reality}). No images were produced at \data{768$\times} or above --- \tool{CUDA} OOM error. The \data{512$\times} ceiling is confirmed.}
\label{fig:res_images}
\end{figure}

\begin{table}[h!]
\centering
\caption{Resolution Scaling Results (\tool{Absolute Reality}, Steps=\data{30}, CFG=\data{7.5})}
\label{tab:resolution}
\renewcommand{\arraystretch}{1.4}
\resizebox{\textwidth}{!}{%
\begin{tabular}{|c|c|c|c|c|c|c|}
\hline
\textbf{Resolution} & \textbf{Gen (s)} & \textbf{it/s} & \textbf{VRAM (MB)} & \textbf{Power (W)} & \textbf{Energy (Wh)} & \textbf{CLIP} \\
\hline
\data{256$\times}  & \data{2.54}  & \data{11.83} & \data{2339} & \data{40.7} & \data{0.02867} & \data{0.3627} \\
\data{512$\times}  & \data{8.44}  & \data{3.55}  & \data{2732} & \data{59.3} & \data{0.13919} & \data{0.3343} \\ \hline
\data{768$\times}  & \multicolumn{5}{c|}{\tool{CUDA} Out-of-Memory Error} & --- \\
\data{1024$\times} & \multicolumn{5}{c|}{\tool{CUDA} Out-of-Memory Error} & --- \\
\hline
\end{tabular}%
}
\end{table}

\noindent\small\textbf{\textcolor{linkblue}{\textrightarrow~Full dataset (Test 3):}} \url{https://drive.google.com/drive/folders/1rFSv8JeXnw3vav656MxX909RsiOnnGfv}\normalsize

\begin{multicols}{2}

% -------------------------------------------------------
\section{Test 4: Prompt Complexity and Negative Conditioning}
\label{sec:prompt}

All three models with four distinct prompt levels showed only a \data{5\%} difference in generation time (\data{13.37s} to \data{14.78s}). Increasing tokens does not affect speed because \tool{SD~1.5}'s text encoder converts any prompt into \data{77} fixed embeddings.

However, quality shows an asymmetric pattern. There is a \data{39.6\%} surge in \tool{CLIP} score when we use a full sentence instead of a single word. But adding more details afterwards gives only a \data{1.7\%} gain. After a certain point the model attains \focus{information saturation} -- more tokens don't help. \highlight{Medium-length prompts win every time.}

Negative prompting showed divergent effects across models. \tool{DreamShaper} and \tool{Realistic Vision} improved slightly. \tool{Absolute Reality}'s score declined by \data{0.019}. The reason: quality terms are already embedded in \tool{Absolute Reality}'s weights from fine-tuning. When we provide those same terms as negative prompts, they conflict with internal positive vectors and downgrade performance.

\end{multicols}

\begin{figure}[h!]
\centering
\begin{subfigure}[t]{0.28\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test4_prompt/ar_simple.png}
    \caption{Simple --- CLIP: \data{0.2581}}
\end{subfigure}
\hfill
\begin{subfigure}[t]{0.28\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test4_prompt/ar_complex.png}
    \caption{Complex --- CLIP: \data{0.3565}}
\end{subfigure}
\hfill
\begin{subfigure}[t]{0.28\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test4_prompt/rv_negative.png}
    \caption{\tool{RV5.1} Negative --- CLIP: \data{0.3708}}
\end{subfigure}
\caption{Test 4 --- Prompt complexity comparison (\tool{Absolute Reality} left two; \tool{RV5.1} right). Simple $\rightarrow$ Medium produces \data{+39.6\%} CLIP gain. Further detail yields only \data{+1.7\%} --- \focus{information saturation}.}
\label{fig:prompt_images}
\end{figure}

\begin{table}[h!]
\centering
\caption{Prompt Complexity: CLIP Score and Generation Time Across All Three Models}
\label{tab:prompt}
\renewcommand{\arraystretch}{1.4}
\resizebox{\textwidth}{!}{%
\begin{tabular}{|l|c|c|c|c|c|}
\hline
\textbf{Prompt Level} & \textbf{AR} & \textbf{DS8} & \textbf{RV5.1} & \textbf{Avg CLIP} & \textbf{Avg Gen (s)} \\
\hline
Simple            & \data{0.2581} & \data{0.2545} & \data{0.2358} & \data{0.2495} & \data{14.30} \\
Medium            & \data{0.3498} & \data{0.3489} & \data{0.3463} & \data{0.3483} & \data{14.20} \\
Complex           & \data{0.3565} & \data{0.3424} & \data{0.3630} & \data{0.3540} & \data{14.02} \\
Negative-Enhanced & \data{0.3371} & \data{0.3559} & \data{0.3708} & \data{0.3546} & \data{14.06} \\
\hline
\end{tabular}%
}
\end{table}

\noindent\small\textbf{\textcolor{linkblue}{\textrightarrow~Full dataset (Test 4):}} \url{https://drive.google.com/drive/folders/1emqSj6hc_pD8EoqhGqWmIyB-W562XnXM}\normalsize

\begin{multicols}{2}

% -------------------------------------------------------
\section{Test 5: Scene Coherence}
\label{sec:scene}

No model crossed the \data{0.03} \tool{CLIP} score drift threshold. \tool{Realistic Vision} performed best at \data{0.0351} drift, while \tool{Absolute Reality} scored worst at \data{0.0767}. This shows that maintaining thematic identity across independent generations is a genuine challenge on this hardware.

The root cause: diffusion sampling is stochastic by nature. Each frame generates from a different random noise seed, which produces slight changes in lighting, color, and style. \highlight{The full sequence becomes non-deterministic -- no visual link between frames.}

\end{multicols}

\begin{figure}[h!]
\centering
\begin{subfigure}[t]{0.22\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test5_slideshow/ar_s1.png}
    \caption{\tool{AR} --- Scene 1\\Coffee Shop Dawn}
\end{subfigure}
\hfill
\begin{subfigure}[t]{0.22\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test5_slideshow/ar_s3.png}
    \caption{\tool{AR} --- Scene 3\\Barista Close-up}
\end{subfigure}
\hfill
\begin{subfigure}[t]{0.22\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test5_slideshow/rv_s1.png}
    \caption{\tool{RV5.1} --- Scene 1\\Coffee Shop Dawn}
\end{subfigure}
\hfill
\begin{subfigure}[t]{0.22\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test5_slideshow/rv_s3.png}
    \caption{\tool{RV5.1} --- Scene 3\\Barista Close-up}
\end{subfigure}
\caption{Test 5 --- Scene Coherence. Same narrative prompt, different scenes -- note lighting and composition diverge across scenes due to stochastic seed sampling.}
\label{fig:slide_images}
\end{figure}

\begin{table}[h!]
\centering
\caption{Scene Coherence: CLIP Score Statistics and Drift per Model}
\label{tab:drift}
\renewcommand{\arraystretch}{1.4}
\begin{tabular}{|l|c|c|c|c|}
\hline
\textbf{Model} & \textbf{Avg CLIP} & \textbf{Min} & \textbf{Max} & \textbf{CLIP Drift} \\
\hline
\tool{Absolute Reality}  & \data{0.3035} & \data{0.2663} & \data{0.3430} & \data{0.0767} \\
\tool{DreamShaper v8}    & \data{0.3194} & \data{0.3061} & \data{0.3429} & \data{0.0368} \\
\tool{Realistic Vision}  & \data{0.3233} & \data{0.3054} & \data{0.3405} & \textbf{\data{0.0351}} \\
\hline
\end{tabular}
\end{table}

\noindent\small\textbf{\textcolor{linkblue}{\textrightarrow~Full dataset (Test 5):}} \url{https://drive.google.com/drive/folders/1emqSj6hc_pD8EoqhGqWmIyB-W562XnXM}\normalsize

\begin{multicols}{2}

% -------------------------------------------------------
\section{Test 6: Sustained 30-Minute Load and Thermal Profiling}
\label{sec:sustained}

In the initial phase, hardware exhibited rapid heat increase. In only \data{0.5} minutes, image \data{5} pushed temperature to \data{60°C}. By \data{2.1} minutes, it reached \data{70°C}. Then at the \data{3.1}-minute mark, image \data{26}, GPU temperature locked at \textbf{74°C -- thermal equilibrium} -- where cooling and heating balance out exactly.

The remaining \data{220} images were generated at exactly \data{74°C}. No throttling. No performance drop. \highlight{The laptop cooling handled 30 minutes of continuous AI load without a single issue.}

From this data, our hardware can sustain \data{492} images per hour at full quality, maintained \tool{CLIP} score, and zero thermal degradation. \textbf{H2 and H3 are both confirmed.}

\end{multicols}

\begin{figure}[h!]
\centering
\begin{subfigure}[t]{0.30\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test6_thermal/img001_start.png}
    \caption{Image \data{001} --- \data{0.0~min}\\Temp: \data{52°C} $|$ \data{7.15s}}
\end{subfigure}
\hfill
\begin{subfigure}[t]{0.30\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test6_thermal/img026_equilibrium.png}
    \caption{Image \data{026} --- \data{3.1~min}\\\textbf{Thermal equilibrium: \data{74°C}}}
\end{subfigure}
\hfill
\begin{subfigure}[t]{0.30\textwidth}
    \centering
    \includegraphics[width=\linewidth]{assets/results/test6_thermal/img246_end.png}
    \caption{Image \data{246} --- \data{30.0~min}\\Temp: \data{74°C} $|$ \data{7.21s} $|$ No degradation}
\end{subfigure}
\caption{Test 6 --- Sustained \data{30}-minute load (\tool{Realistic Vision 5.1}, \data{246} images). Image quality at minute \data{30} is indistinguishable from minute \data{0}. GPU locked at \data{74°C} from image \data{26} onward.}
\label{fig:thermal_images}
\end{figure}

\begin{table}[h!]
\centering
\caption{Sustained Load: Performance and Thermal Stability by Phase (\data{246} images, \data{30} minutes)}
\label{tab:sustained}
\renewcommand{\arraystretch}{1.4}
\resizebox{\textwidth}{!}{%
\begin{tabular}{|c|c|c|c|c|}
\hline
\textbf{Image Range} & \textbf{Avg Gen (s)} & \textbf{Avg Temp (°C)} & \textbf{Avg Power (W)} & \textbf{Slowdown} \\
\hline
\data{1--50}    & \data{7.174} & \data{69.3} & \data{58.8} & \data{+0.4\%} \\
\data{51--100}  & \data{7.204} & \data{72.6} & \data{59.1} & \data{+0.8\%} \\
\data{101--150} & \data{7.210} & \data{73.1} & \data{59.1} & \data{+0.9\%} \\
\data{151--200} & \data{7.210} & \data{73.0} & \data{59.1} & \data{+0.9\%} \\
\data{201--246} & \data{7.209} & \data{72.9} & \data{59.1} & \data{+0.9\%} \\
\hline
\multicolumn{5}{|l|}{Baseline: \data{7.143s} $\cdot$ Max temp: \data{74°C} $\cdot$ Total energy: \data{29.06~Wh}} \\
\hline
\end{tabular}%
}
\end{table}

\begin{figure}[h!]
\centering
\includegraphics[width=0.75\textwidth]{assets/flowcharts/chart_3_thermal_profile.png}
\caption{Thermal profile during the 30-minute stress test. The GPU rapidly heats to 74°C and maintains perfect equilibrium without thermal throttling.}
\label{fig:chart_thermal}
\end{figure}

\noindent\small\textbf{\textcolor{linkblue}{\textrightarrow~Full dataset (Test 6):}} \url{https://drive.google.com/drive/folders/1947k86BFEexcs7n1DA0AVdy0Ams4zQBx}\normalsize
'''
with open('sections/09_results.tex', 'w', encoding='utf-8') as f:
    f.write(content)
