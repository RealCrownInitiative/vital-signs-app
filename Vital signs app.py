import tkinter as tk
from tkinter import messagebox, scrolledtext
import random

# Bible verse function
def get_bible_verse():
    healing_verses = [ ... ]  # Paste your full lists here
    strength_verses = [ ... ]
    faith_verses = [ ... ]
    peace_verses = [ ... ]
    hope_verses = [ ... ]
    bible_verses = healing_verses + strength_verses + peace_verses + faith_verses + hope_verses
    return random.choice(bible_verses)
def clear_fields():
    for entry in [weight_entry, height_entry, systolic_entry, diastolic_entry,
                  sugar_entry, pulse_entry, temp_entry, spo2_entry]:
        entry.delete(0, tk.END)

def save_summary(text):
    with open("realcrown_summary.txt", "w", encoding="utf-8") as file:
        file.write(text)

def copy_to_clipboard(text):
    root.clipboard_clear()
    root.clipboard_append(text)
    messagebox.showinfo("Copied", "Summary copied to clipboard!")

    
# Refactored assessment functions (return strings instead of printing)
def assess_bmi(weight, height, age_group):
    bmi = weight / (height ** 2)
    result = f"\nBMI ASSESSMENT\nYour BMI: {bmi:.1f} (Normal: 18.5–24.9)\n"
    if age_group == "child":
        status = "[INFO] ⚫ Use pediatric growth charts"
        advice = ["Consult a pediatrician for age-specific BMI interpretation"]
    else:
        if bmi < 18.5:
            status = "[LOW] 🔵 Underweight"
            advice = ["Increase calorie intake", "Monitor fatigue", "Seek medical advice"]
        elif bmi < 25:
            status = "[NORMAL] ⚫ Healthy weight"
            advice = ["Maintain balanced diet", "Exercise regularly", "Monitor weight"]
        elif bmi < 30:
            status = "[HIGH] 🔴 Overweight"
            advice = ["Reduce processed foods", "Increase activity", "Consider nutrition counseling"]
        else:
            status = "[HIGH] 🔴 Obese"
            advice = ["Consult healthcare provider", "Follow weight loss plan", "Monitor related conditions"]
    result += f"Status: {status}\nRecommendations:\n" + "\n".join(f"- {tip}" for tip in advice)
    return result

def assess_blood_pressure(systolic, diastolic, age_group):
    result = f"\nBLOOD PRESSURE ASSESSMENT\nSystolic: {systolic} mmHg | Diastolic: {diastolic} mmHg (Normal: 90–120 / 60–80)\n"
    if age_group == "child":
        status = "[INFO] ⚫ Use pediatric BP charts"
        advice = ["Consult a pediatrician for accurate interpretation"]
    else:
        if systolic < 90 or diastolic < 60:
            status = "[LOW] 🔵 Low Blood Pressure"
            advice = ["Stay hydrated", "Avoid sudden posture changes", "Seek medical advice"]
        elif systolic <= 120 and diastolic <= 80:
            status = "[NORMAL] ⚫ Normal Blood Pressure"
            advice = ["Maintain healthy lifestyle", "Monitor BP", "Reduce stress"]
        elif systolic <= 139 or diastolic <= 89:
            status = "[HIGH] 🔴 Prehypertension"
            advice = ["Reduce salt intake", "Exercise regularly", "Monitor BP weekly"]
        else:
            status = "[HIGH] 🔴 Hypertension"
            advice = ["Consult doctor", "Follow treatment", "Monitor BP daily"]
    result += f"Status: {status}\nRecommendations:\n" + "\n".join(f"- {tip}" for tip in advice)
    return result

def assess_blood_sugar(value, unit, sugar_type, age_group):
    value_mgdl = value * 18 if unit == "mmol" else value
    result = f"\nBLOOD SUGAR ASSESSMENT\nTest Type: {sugar_type.upper()} | Age Group: {age_group.capitalize()}\n"
    result += f"Blood Sugar: {value:.1f} {unit} (Converted: {value_mgdl:.1f} mg/dL)\n"
    if sugar_type == "fbs":
        result += "Normal Range (FBS): 70–99 mg/dL\n"
        low, normal_max, prediabetes_max = 70, 99, 125
    else:
        result += "Normal Range (RBS): 70–140 mg/dL\n"
        low, normal_max, prediabetes_max = 70, 140, 199
    if value_mgdl < low:
        status = "[LOW] 🔵 Low Blood Sugar"
        advice = ["Eat quick sugar", "Monitor symptoms", "Seek medical advice"]
    elif value_mgdl <= normal_max:
        status = "[NORMAL] ⚫ Normal Blood Sugar"
        advice = ["Balanced diet", "Exercise", "Routine monitoring"]
    elif value_mgdl <= prediabetes_max:
        status = "[HIGH] 🔴 Prediabetes"
        advice = ["Reduce refined carbs", "Increase activity", "Get screenings"]
    else:
        status = "[HIGH] 🔴 Diabetes"
        advice = ["Consult doctor", "Follow diabetic diet", "Monitor daily"]
    result += f"Status: {status}\nRecommendations:\n" + "\n".join(f"- {tip}" for tip in advice)
    return result

def assess_heart_rate(pulse, age_group):
    result = f"\nHEART RATE ASSESSMENT\nPulse: {pulse} bpm\n"
    if age_group == "child":
        result += "Normal Range: 70–110 bpm\n"
        low, high = 70, 110
    else:
        result += "Normal Range: 60–100 bpm\n"
        low, high = 60, 100
    if pulse < low:
        status = "[LOW] 🔵 Bradycardia"
        advice = ["Check for fatigue", "Avoid overexertion", "Consult doctor if persistent"]
    elif pulse <= high:
        status = "[NORMAL] ⚫ Normal Heart Rate"
        advice = ["Maintain fitness", "Monitor during rest and activity", "Stay hydrated"]
    else:
        status = "[HIGH] 🔴 Tachycardia"
        advice = ["Reduce caffeine/stress", "Rest adequately", "Seek medical evaluation"]
    result += f"Status: {status}\nRecommendations:\n" + "\n".join(f"- {tip}" for tip in advice)
    return result

def assess_temperature(temp_celsius):
    result = f"\nBODY TEMPERATURE ASSESSMENT\nTemperature: {temp_celsius:.1f} °C (Normal: 36.0–37.5 °C)\n"
    if temp_celsius < 36.0:
        status = "[LOW] 🔵 Hypothermia"
        advice = ["Warm up gradually", "Avoid cold exposure", "Seek medical help if severe"]
    elif temp_celsius <= 37.5:
        status = "[NORMAL] ⚫ Normal Temperature"
        advice = ["Maintain hydration", "Monitor if symptoms arise"]
    else:
        status = "[HIGH] 🔴 Fever"
        advice = ["Rest", "Take antipyretics if needed", "Consult doctor if persistent"]
    result += f"Status: {status}\nRecommendations:\n" + "\n".join(f"- {tip}" for tip in advice)
    return result

def assess_spo2(spo2):
    result = f"\nOXYGEN SATURATION ASSESSMENT\nSpO₂: {spo2}% (Normal: ≥95%)\n"
    if spo2 >= 95:
        status = "[NORMAL] ⚫ Normal Oxygen Level"
        advice = ["Continue healthy breathing", "Monitor during illness"]
    elif spo2 >= 90:
        status = "[LOW] 🔵 Mild Hypoxia"
        advice = ["Practice deep breathing", "Avoid smoking", "Consult doctor if symptoms occur"]
    else:
        status = "[LOW] 🔴 Severe Hypoxia"
        advice = ["Seek emergency care", "Use oxygen support if prescribed"]
    result += f"Status: {status}\nRecommendations:\n" + "\n".join(f"- {tip}" for tip in advice)
    return result

# GUI setup
root = tk.Tk()
root.title("REALCROWN VITAL SIGNS ASSESSMENT")
root.geometry("600x800")

tk.Label(root, text="REALCROWN VITAL SIGNS ASSESSMENT", font=("Arial", 14, "bold")).pack(pady=10)
tk.Label(root, text="Developed by: Sseguya Stephen Jonathan", fg="green").pack()
tk.Label(root, text="Sponsored by REAL CROWN INITIATIVE", fg="blue").pack(pady=5)

# Input fields
def add_field(label_text):
    tk.Label(root, text=label_text).pack()
    entry = tk.Entry(root)
    entry.pack()
    return entry

age_var = tk.StringVar(value="adult")
tk.Label(root, text="Age Group:").pack()
tk.OptionMenu(root, age_var, "child", "adolescent", "adult").pack()

weight_entry = add_field("Weight (kg):")
height_entry = add_field("Height (m):")
systolic_entry = add_field("Systolic BP (mmHg):")
diastolic_entry = add_field("Diastolic BP (mmHg):")
sugar_entry = add_field("Blood Sugar:")
pulse_entry = add_field("Heart Rate (bpm):")
temp_entry = add_field("Body Temperature (°C):")
spo2_entry = add_field("Oxygen Saturation (%):")

# Sugar unit and type
tk.Label(root, text="Blood Sugar Unit:").pack()
sugar_unit_var = tk.StringVar(value="mg")
tk.OptionMenu(root, sugar_unit_var, "mg", "mmol").pack()

tk.Label(root, text="Blood Sugar Type:").pack()
sugar_type_var = tk.StringVar(value="fbs")
tk.OptionMenu(root, sugar_type_var, "fbs", "rbs").pack()

# Run button
def run_assessment():
    try:
        age = age_var.get()
        weight = float(weight_entry.get())
        height = float(height_entry.get())
        systolic = int(systolic_entry.get())
        diastolic = int(diastolic_entry.get())
        sugar = float(sugar_entry.get())
        sugar_unit = sugar_unit_var.get()
        sugar_type = sugar_type_var.get()
        pulse = int(pulse_entry.get())
        temp = float(temp_entry.get())
        spo2 = int(spo2_entry.get())

        # Bible verse list
        bible_verses = [
            "3 John 1:2 — 'Beloved, I pray that you may prosper in all things and be in health, just as your soul prospers.'",
            "Jeremiah 30:17 — 'For I will restore health to you and heal you of your wounds,' says the Lord.",
            "Proverbs 17:22 — 'A cheerful heart is good medicine, but a crushed spirit dries up the bones.'",
            "Isaiah 40:31 — 'But those who hope in the Lord will renew their strength.'",
            "Psalm 147:3 — 'He heals the brokenhearted and binds up their wounds.'"
        ]

        # Select a random verse
        import random
        verse = random.choice(bible_verses)

        # Compile results
        results = []
        results.append(assess_bmi(weight, height, age))
        results.append(assess_blood_pressure(systolic, diastolic, age))
        results.append(assess_blood_sugar(sugar, sugar_unit, sugar_type, age))
        results.append(assess_heart_rate(pulse, age))
        results.append(assess_temperature(temp))
        results.append(assess_spo2(spo2))
        results.append(f"\n📖 BIBLE VERSE OF THE DAY\n{verse}")

        # Create new window for results
        result_window = tk.Toplevel(root)
        result_window.title("Assessment Summary")
        result_window.geometry("600x700")

        tk.Label(result_window, text="REALCROWN VITAL SIGNS SUMMARY", font=("Arial", 12, "bold")).pack(pady=10)

        result_text = scrolledtext.ScrolledText(result_window, width=70, height=35, wrap=tk.WORD)
        result_text.pack(padx=10, pady=10)

        result_text.insert(tk.END, "\n\n".join(results))

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers in all fields.")

# Run button
tk.Button(root, text="Run Assessment", command=run_assessment, bg="lightblue").pack(pady=10)

# Keep the window running
root.mainloop()
