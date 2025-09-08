import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
import numpy as np
from scrambling import apply_scrambling

class PCM_GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Pulse Coded Modulation - Scrambling")
        self.root.state('zoomed')
        self.root.configure(bg="#f0f0f0")

        style = ttk.Style()
        style.configure("TLabel", font=("Arial", 14), background="#f0f0f0")
        style.configure("TButton", font=("Arial", 12), padding=6)
        style.configure("TCombobox", font=("Arial", 12))

        frame = ttk.Frame(root, padding=20)
        frame.pack(pady=20)

        ttk.Label(frame, text="Select Scrambling Technique:", font=("Arial", 16, "bold")).pack(pady=10)
        self.method_var = tk.StringVar()

        self.method_combobox = ttk.Combobox(frame, textvariable=self.method_var,
                                           values=["B8ZS", "HDB3"], state='readonly',
                                           font=("Arial", 12))
        self.method_combobox.pack(pady=5)

        ttk.Label(frame, text="Enter Binary Sequence:", font=("Arial", 16, "bold")).pack(pady=10)
        self.binary_entry = ttk.Entry(frame, font=("Arial", 14), width=50)
        self.binary_entry.pack(pady=5)

        self.extra_var = tk.StringVar()
        self.extra_label = ttk.Label(frame, text="", font=("Arial", 14))
        self.extra_label.pack()
        self.extra_entry = ttk.Entry(frame, textvariable=self.extra_var,
                                   font=("Arial", 14), width=15)
        self.extra_entry.pack(pady=5)

        self.method_combobox.bind("<<ComboboxSelected>>", self.update_extra_input)

        ttk.Button(frame, text="Scramble & Plot", command=self.process_input,
                  style="TButton").pack(pady=20)

    def update_extra_input(self, event):
        method = self.method_var.get()
        if method == "B8ZS":
            self.extra_label.config(text="Enter previous level (Positive/Negative):")
        elif method == "HDB3":
            self.extra_label.config(text="Enter non-zero level count (number):")

    def process_input(self):
        binary_seq = self.binary_entry.get().strip()
        method = self.method_var.get()
        extra_info = self.extra_var.get().strip()

        if not binary_seq or not method or not extra_info:
            messagebox.showerror("Input Error", "All fields must be filled!")
            return

        # Validate binary sequence
        if not all(bit in ('0', '1') for bit in binary_seq):
            messagebox.showerror("Input Error", "Binary sequence should contain only 0s and 1s")
            return

        if method == "HDB3":
            if not extra_info.isdigit():
                messagebox.showerror("Input Error", "For HDB3, enter a number for non-zero count")
                return
            count_nonzero = int(extra_info)
            if count_nonzero < 0:
                messagebox.showerror("Input Error", "Non-zero count cannot be negative")
                return
        elif method == "B8ZS":
            if extra_info.lower() not in ("positive", "negative"):
                messagebox.showerror("Input Error", "For B8ZS, enter 'Positive' or 'Negative'")
                return

        scrambled_signal = apply_scrambling(binary_seq, method, extra_info)
        self.plot_waveform(scrambled_signal, binary_seq)

    def plot_waveform(self, scrambled_signal, binary_seq):
        plt.figure(figsize=(12, 6))
        plt.title(f"Scrambled {self.method_var.get()} Signal", fontsize=14)
        plt.xlabel("Bit Position", fontsize=12)
        plt.ylabel("Voltage Level", fontsize=12)

        # Create time axis
        time = np.arange(len(scrambled_signal))

        # Plot the stepped waveform
        plt.step(time, scrambled_signal, where='post', color='b', linewidth=2)

        # Add markers for each bit
        plt.plot(time, scrambled_signal, 'o', color='b', markersize=8)

        # Add grid and zero line
        plt.axhline(0, color='black', linewidth=0.5)
        plt.grid(True, which='both', linestyle='--', linewidth=0.5)

        # Add voltage values
        for i, val in enumerate(scrambled_signal):
            plt.text(i, val+0.2, str(val), ha='center')

        # Add binary sequence at bottom
        for i, bit in enumerate(binary_seq):
            plt.text(i, -1.5, bit, ha='center', fontsize=12)

        plt.ylim(-2, 2)
        plt.show()

if __name__ == "__main__":
    root = tk.Tk()
    app = PCM_GUI(root)
    root.mainloop()