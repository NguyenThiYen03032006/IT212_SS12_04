import random

first_names = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Huỳnh", "Phan", "Vũ", "Võ", "Đặng", "Bùi", "Đỗ", "Hồ", "Ngô", "Dương", "Lý"]
middle_names_male = ["Văn", "Đăng", "Minh", "Quang", "Anh", "Đức", "Hữu", "Khắc", "Mạnh", "Phước", "Hoàng"]
middle_names_female = ["Thị", "Hồng", "Phương", "Ngọc", "Thu", "Tuyết", "Mai", "Cát", "Như", "Ánh"]
last_names_male = ["Anh", "Bình", "Cường", "Dũng", "Duy", "Đông", "Đạt", "Hải", "Hùng", "Huy", "Khoa", "Lâm", "Long", "Minh", "Nam", "Phong", "Phúc", "Quân", "Sơn", "Tùng", "Tuấn", "Việt", "Vy"]
last_names_female = ["An", "Bình", "Chi", "Diệp", "Dung", "Đào", "Giang", "Hà", "Hương", "Huyền", "Khánh", "Lan", "Linh", "Mai", "Nga", "Nhi", "Oanh", "Phương", "Quỳnh", "Thảo", "Trang", "Trinh", "Vân", "Yến"]

def remove_accents(input_str):
    s1 = u'ÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝàáâãèéêìíòóôõùúýĂăĐđĨĩŨũƠơƯưẠạẢảẤấẦầẨẩẪẫẬậẮắẰằẲẳẴẵẬcẤdẮeẰfẲgẴhẬiỐốỒồỔổỖỗỘộỚớỜờỞởỠỡỢợỤụỦủỨứỪừỬửỮữỰựỲỳỶỷỸỹỴỵ'
    s0 = u'AAAAEEEIIOOOOUUYaaaaeeeiioooouuyAaDdIiUuOoUuAaAaAaAaAaAaAaAaAaAaAaAaAadAeAfAgAhAiOoOoOoOoOoOoOoOoOoOoOoOoUuUuUuUuUuUuUuYyYyYyYy'
    # Map accents
    res = []
    for c in input_str:
        idx = s1.find(c)
        if idx != -1:
            res.append(s0[idx])
        else:
            res.append(c)
    return "".join(res)

def generate_email(name):
    # e.g., "Nguyễn Văn Anh" -> "anh.nguyenvan@gmail.com"
    parts = name.lower().split()
    if len(parts) >= 2:
        last = remove_accents(parts[-1])
        first_middles = "".join([remove_accents(p) for p in parts[:-1]])
        email = f"{last}.{first_middles}@gmail.com"
    else:
        email = f"{remove_accents(parts[0])}@gmail.com"
    return email

# Generate lists
used_phones = set()
used_emails = set()
used_cccds = set()

data = []
random.seed(42)  # For deterministic output

prefixes = ["03", "05", "07", "08", "09"]

while len(data) < 50:
    is_male = random.choice([True, False])
    first = random.choice(first_names)
    if is_male:
        mid = random.choice(middle_names_male)
        last = random.choice(last_names_male)
    else:
        mid = random.choice(middle_names_female)
        last = random.choice(last_names_female)
    
    fullName = f"{first} {mid} {last}"
    
    # Phone number (10 digits)
    phone = random.choice(prefixes) + "".join([str(random.randint(0, 9)) for _ in range(8)])
    
    # Email
    email = generate_email(fullName)
    # Ensure email is unique by adding a number if it is duplicate
    base_email = email.split('@')[0]
    domain = email.split('@')[1]
    counter = 1
    while email in used_emails:
        email = f"{base_email}{counter}@{domain}"
        counter += 1
        
    # Citizen ID (12 digits)
    # E.g. starts with 0 (national prefix) + 3 digits region/year + 8 digits rand
    citizenId = "0" + "".join([str(random.randint(0, 9)) for _ in range(11)])
    
    if phone not in used_phones and citizenId not in used_cccds:
        used_phones.add(phone)
        used_emails.add(email)
        used_cccds.add(citizenId)
        data.append((fullName, phone, email, citizenId))

# Write to CSV
import os
csv_dir = r"C:\Users\nguye\.gemini\antigravity\brain\c512728c-0ef3-4f48-9c6d-ed557e901af5"
os.makedirs(csv_dir, exist_ok=True)
csv_path = os.path.join(csv_dir, "customer_test_data.csv")

with open(csv_path, "w", encoding="utf-8") as f:
    f.write("fullName,phone,email,citizenId\n")
    for row in data:
        f.write(f'"{row[0]}",{row[1]},{row[2]},{row[3]}\n')

print(f"Generated 50 unique rows successfully to {csv_path}")
