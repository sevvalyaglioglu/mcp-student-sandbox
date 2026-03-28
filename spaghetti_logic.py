import logging

# Logging yapılandırması
logging.basicConfig(
    filename="log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def calculate_value(data_item):
    """Bir veri öğesi için işlenmiş değeri hesapla."""
    return data_item * 1.15

def format_value(value):
    """Değeri görüntüleme için biçimlendir."""
    return f"Total: {value:.2f}"

def log_results(results):
    """Sonuçları bir dosyaya kaydet."""
    logging.info(results)

def process_data(data):
    """Veri öğelerini işleyen ana fonksiyon."""
    results = []
    for item in data:
        value = calculate_value(item)
        formatted_value = format_value(value)
        print(formatted_value)
        results.append(value)
    log_results(results)
    return results