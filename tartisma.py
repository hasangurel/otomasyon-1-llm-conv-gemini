import os
import sys
import google.generativeai as genai
from dotenv import load_dotenv
from colorama import init, Fore, Style

# Fix encoding for Turkish characters in Windows
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

# Initialize colorama
init(autoreset=True)

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print(Fore.RED + "Hata: .env dosyasında GEMINI_API_KEY bulunamadı.")
    print(Fore.YELLOW + "Lütfen .env dosyasını oluşturup API anahtarınızı ekleyin.")
    sys.exit(1)

genai.configure(api_key=API_KEY)

# Model configuration
generation_config = {
    "temperature": 0.7,
    "top_p": 0.95,
    "top_k": 64,
    "max_output_tokens": 8192,
}

model_name = "models/gemini-2.5-flash"

def get_response(role_name, system_instruction, prompt):
    print(Fore.CYAN + f"\n[{role_name} düşünüyor...]")
    try:
        model = genai.GenerativeModel(
            model_name=model_name,
            generation_config=generation_config
        )
        # Merge system instruction into prompt
        full_prompt = f"{system_instruction}\n\n{prompt}"
        print(Fore.YELLOW + f"[API çağrısı yapılıyor...]")
        response = model.generate_content(full_prompt)
        print(Fore.GREEN + f"[Yanıt alındı!]")
        return response.text
    except Exception as e:
        print(Fore.RED + f"\n❌ HATA ({role_name}): {str(e)}")
        print(Fore.YELLOW + f"Hata tipi: {type(e).__name__}")
        return f"[HATA: {role_name} yanıt veremedi - {str(e)}]"

def main():
    print(Fore.MAGENTA + Style.BRIGHT + "=== Gemini Tartışma Simülasyonu ===")
    print("Sistem başlatılıyor: Tez, Antitez ve Hakem hazırlanıyor...\n")

    user_question = input(Fore.YELLOW + "Tartışma sorunuzu girin: ").strip()

    if not user_question:
        print(Fore.RED + "Soru girmediniz. Program sonlandırılıyor.")
        return

    # Tartışma geçmişini tutacağız
    conversation_history = []
    
    # TEZ ve ANTİTEZ için sistem talimatları
    tez_instruction = """
    Sen Gemini Chat #1 - TEZ'sin.
    Görevin: Kullanıcının sorduğu soruya net ve güçlü bir şekilde "EVET" tarafını savunmak.
    - Mantıklı argümanlar, örnekler ve gerekçeler sun.
    - Duygusal değil, analitik ve ikna edici ol.
    - Kesinlikle "EVET" pozisyonunu koru.
    - Karşı tarafın argümanlarını oku ve onlara yanıt ver.
    - Her yanıtında yeni argümanlar ekle ve pozisyonunu güçlendir.
    """
    
    antitez_instruction = """
    Sen Gemini Chat #2 - ANTİTEZ'sin.
    Görevin: Kullanıcının sorduğu soruya net ve güçlü bir şekilde "HAYIR" tarafını savunmak.
    - Tezin savunabileceği noktalara ve genel kabul gören olumlu görüşlere saldır.
    - Tezin zayıf noktalarına saldıran argümanlar üret.
    - Karşı örnekler ve riskleri anlat.
    - Kesinlikle "HAYIR" pozisyonunu koru.
    - Karşı tarafın argümanlarını oku ve onlara yanıt ver.
    - Her yanıtında yeni argümanlar ekle ve pozisyonunu güçlendir.
    """

    # 3 TUR TARTIŞMA
    num_rounds = 3
    print(Fore.CYAN + f"\n🔥 {num_rounds} turlu tartışma başlıyor...\n")
    
    for round_num in range(1, num_rounds + 1):
        print(Fore.MAGENTA + Style.BRIGHT + f"\n{'='*60}")
        print(Fore.MAGENTA + Style.BRIGHT + f"TUR {round_num}")
        print(Fore.MAGENTA + Style.BRIGHT + f"{'='*60}\n")
        
        # TEZ'in yanıtı
        if round_num == 1:
            tez_prompt = f"SORU: {user_question}\n\nİlk argümanlarını sun."
        else:
            tez_prompt = f"""SORU: {user_question}

TARTIŞMA GEÇMİŞİ:
{chr(10).join(conversation_history)}

Karşı tarafın son argümanlarını oku ve yanıtla. Yeni argümanlar ekle."""
        
        tez_response = get_response("TEZ", tez_instruction, tez_prompt)
        print(Fore.GREEN + f"\n💚 TEZ (TUR {round_num}):")
        print(Fore.GREEN + tez_response)
        conversation_history.append(f"[TEZ - TUR {round_num}]: {tez_response}")
        
        # ANTİTEZ'in yanıtı
        if round_num == 1:
            antitez_prompt = f"SORU: {user_question}\n\nTEZ'in argümanı:\n{tez_response}\n\nŞimdi sen yanıtla ve kendi argümanlarını sun."
        else:
            antitez_prompt = f"""SORU: {user_question}

TARTIŞMA GEÇMİŞİ:
{chr(10).join(conversation_history)}

Karşı tarafın son argümanlarını oku ve yanıtla. Yeni argümanlar ekle."""
        
        antitez_response = get_response("ANTİTEZ", antitez_instruction, antitez_prompt)
        print(Fore.RED + f"\n❤️ ANTİTEZ (TUR {round_num}):")
        print(Fore.RED + antitez_response)
        conversation_history.append(f"[ANTİTEZ - TUR {round_num}]: {antitez_response}")

    # HAKEM KARAR VERİYOR
    print(Fore.MAGENTA + Style.BRIGHT + f"\n\n{'='*60}")
    print(Fore.MAGENTA + Style.BRIGHT + "HAKEM KARAR VERİYOR")
    print(Fore.MAGENTA + Style.BRIGHT + f"{'='*60}\n")
    
    hakem_instruction = """
    Sen Gemini Chat #3 - HAKEM ve KARAR VERİCİSİN.
    Görevin:
    1. Sana verilen Soru ve tüm tartışma geçmişini tarafsızca analiz etmek.
    2. Her iki tarafın da en güçlü argümanlarını belirlemek.
    3. Hangisinin daha güçlü olduğunu ve nedenlerini açıklamak.
    4. Sonunda tek bir net sonuç cümlesi üretmek.
    
    Kurallar:
    - Asla taraf tutuyormuş gibi konuşma, objektif ol.
    - Sonuç "hem öyle hem böyle" olmasın, net bir KARAR ver.
    - Gereksiz uzunluktan kaçın, netlik öncelik.
    - Akademik ama anlaşılır bir dil kullan.
    
    Çıktı Formatın (Buna kesinlikle uy):
    Soru:
    <kullanıcının sorusu>

    Tartışma Özeti:
    Tez tarafının en güçlü argümanları (kısa maddeler)
    Antitez tarafının en güçlü argümanları (kısa maddeler)

    Nihai Karar:
    <tek paragraf, net, karar verilmiş sonuç>
    """
    
    hakem_input = f"""
    SORU: {user_question}
    
    TARTIŞMA GEÇMİŞİ ({num_rounds} TUR):
    {chr(10).join(conversation_history)}
    """
    
    hakem_response = get_response("HAKEM", hakem_instruction, hakem_input)
    
    print(Fore.BLUE + Style.BRIGHT + f"\n⚖️ NİHAİ KARAR:\n")
    print(Fore.BLUE + hakem_response)

if __name__ == "__main__":
    main()
