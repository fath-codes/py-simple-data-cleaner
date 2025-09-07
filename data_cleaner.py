# data_cleaner.py

def read_data_from_file(filepath):
    '''
    Membaca data baris per baris dari file teks.

    Args:
        filepath (str): Lokasi file teks yang akan dibaca.

    Returns:
        list: List berisi setiap baris dari file sebagai string.
    '''
    lines = []
    try:
        with open(filepath, 'r') as file:
            for line in file:
                # .strip() untuk menghilangkan newline dan spasi di ujung
                lines.append(line.strip())
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
    return lines


def parse_line(line_string):
    """
    Memecah string baris data menjadi list kolom dan membersihkan spasi ekstra.

    Args:
        line_string: Tiap baris dari raw_data

    Returns:
        list : Satu baris data yang sudah diubah menjadi list kolom dan dibersihkan dari spasi ekstra
    """

    # Membuat variabel tempat menyimpan data yang sudah dibersihkan
    cleaned_columns = []
    # Memecah string baris data menjadi list kolom yang dipisahkan dengan ','
    raw_columns = line_string.split(',')
    # Melakukan pengecekekan tiap kolom sekaligus pembersihan jika ada spasi di awal/akhir
    for item in raw_columns:
        cleaned_columns.append(item.strip())
    return cleaned_columns


def normalize_text_field(text_value):
    """
    Mengubah teks menjadi format Title Case.
    """
    normalize_text = text_value.strip().lower().title()
    return normalize_text


def clean_data(raw_data_lines):
    """
    Mengambil list baris data mentah, memisahkan header,
    dan membersihkan setiap baris data menjadi list of lists.

    Args:
        raw_data_lines (list): File data mentah yang akan dibersihkan

    Returns:
        list : File data yang telah dibersihkan
    """

    # Membuat variabel tempat menyimpan data yang sudah bersih
    cleaned_structured_data = []

    # Memisahkan antara header dan data
    header_line = raw_data_lines[0]
    data_lines = raw_data_lines[1:]

    parsed_header = parse_line(header_line)

    # Proses pembersihan data tiap baris kemudian disimpan di variabel yang telah dibuat tadi
    for data_line in data_lines:
        parsed_rows = parse_line(data_line)

        for i, value in enumerate(parsed_rows):
            parsed_rows[i] = value.strip()
            if parsed_rows[i] == '':
                parsed_rows[i] = None
            elif i == 1 or i == 4:
                parsed_rows[1] = normalize_text_field(parsed_rows[1])
                parsed_rows[4] = normalize_text_field(parsed_rows[4])

        cleaned_structured_data.append(parsed_rows)
    return parsed_header, cleaned_structured_data
