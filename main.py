from pyscript import document

def compute_gwa(event=None):
    # Get output elements
    student_info = document.getElementById("student_info")
    summary_div = document.getElementById("summary")
    output_div = document.getElementById("output")

    # Clear previous outputs
    student_info.innerText = ""
    summary_div.innerText = ""
    output_div.innerText = ""

    # Get student info
    first_name = document.getElementById("first_name").value.strip()
    last_name = document.getElementById("last_name").value.strip()

    if not first_name or not last_name:
        output_div.innerText = "⚠️ Please enter your full name."
        return

    try:
        science = float(document.getElementById("science").value)
        math = float(document.getElementById("math").value)
        english = float(document.getElementById("english").value)
        filipino = float(document.getElementById("filipino").value)
        ict = float(document.getElementById("ict").value)
        pe = float(document.getElementById("pe").value)
    except ValueError:
        output_div.innerText = "⚠️ Please enter valid numeric grades."
        return

    # Weights
    weights = {
        "Science": 5,
        "Math": 5,
        "English": 5,
        "Filipino": 3,
        "ICT": 2,
        "PE": 1
    }

    weighted_sum = (
        science * 5 +
        math * 5 +
        english * 5 +
        filipino * 3 +
        ict * 2 +
        pe * 1
    )

    gwa = weighted_sum / sum(weights.values())

    # Display results
    student_info.innerText = f"Name: {first_name} {last_name}"

    summary_div.innerText = (
        f"Science: {science:.0f}\n"
        f"Math: {math:.0f}\n"
        f"English: {english:.0f}\n"
        f"Filipino: {filipino:.0f}\n"
        f"ICT: {ict:.0f}\n"
        f"PE: {pe:.0f}\n\n"
        f"GWA: {gwa:.2f}"
    )

    if gwa >= 75:
        output_div.innerText = "🎉 You passed!"
    else:
        output_div.innerText = "❌ You failed."
