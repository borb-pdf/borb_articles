assert difference > 0
document.append_file("simulated_measurements.csv", csv_data.getvalue().encode("utf-8"))
PDF.write(what=document, where_to=OUTPUT / "output.pdf")
print(f"Final temperature difference: {difference:.2f} C")
