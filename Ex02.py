'''

print(" -- BLOOD DONOR SCREENING SYSTEM -- ")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra diều kiện hiến máu
if donor_age >= 18 or donor_weight >= 50:
print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
print("Result: NOT ELIGIBLE. Thank you for your interest.")

Hệ thống hiện tại đang sử dụng sai toán tử logic or  thay vì toán tử and

and: true khi tất cả đều đúng, false khi có 1 đk sai
or: true khi có một đk đúng, false khi tất cả đều sai

sửa triệt để lỗi này, chúng ta cần thay thế toán tử or bằng and

'''



print("--- BLOOD DONOR SCREENING SYSTEM ---")

try:
    donor_age = int(input("Enter donor's age: "))
    donor_weight = float(input("Enter donor's weight (kg): "))
except ValueError:
    print("Error: Invalid numerical input.")
    exit()

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
    print("Reason(s) for disqualification:")

    if donor_age < 18:
        print("- Age must be 18 or older.")
    if donor_weight < 50:
        print("- Weight must be 50 kg or heavier.")