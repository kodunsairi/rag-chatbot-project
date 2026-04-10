# LangChain RAG Project 🚀

> **Not:** Bu proje, baştan sona **Antigravity** (Yapay Zeka Kodlama Asistanı) ile omuz omuza (pair programming) geliştirilmiştir. 🦾

Bu proje, LangChain, OpenAI ve ChromaDB kullanarak oluşturulmuş temel bir Retrieval-Augmented Generation (RAG) uygulamasıdır. Web üzerinden (örneğin Wikipedia'dan) okuduğu uzun içerikleri bir vektör veritabanına kaydeder ve ardından kullanıcının sorularına sadece bu belgeleri kaynak alarak yanıt verir.

## Özellikler
- **Web Okuma (WebBaseLoader):** Belirtilen bir veya daha fazla URL'deki içeriği alır.
- **Akıllı Metin Bölme:** `RecursiveCharacterTextSplitter` ile uzun metinleri LLM'in anlayabileceği küçük ve örtüşen (overlap) parçalara ayırır.
- **Yerel Vektör Depolama:** `Chroma` kullanarak oluşturulan vektör veritabanı (OpenAI Embeddings) projenizde yer alan `.chroma` klasöründe kalıcı olarak (persist) saklanır.
- **İnteraktif Terminal Botu:** Kullanıcının konsol üzerinden sürekli soru sorabileceği bir döngü ile çalışır (`gpt-3.5-turbo`).

## Kurulum ve Çalıştırma

1. **Bağımlılıkları Yükleyin:**
   ```bash
   pip install -r requirements.txt
   ```

2. **API Anahtarınızı Ayarlayın:**
   Proje dizininde bir `.env` dosyası oluşturun ve içerisine aşağıdaki gibi OpenAI API anahtarınızı girin:
   ```env
   OPENAI_API_KEY=sk-xxxx...
   ```

3. **Uygulamayı Çalıştırın:**
   ```bash
   python main.py
   ```
   Çalıştırdığınızda konsol üzerinde "Senin Sorun:" ibaresi belirecektir. Sorularınızı yazabilir, "exit" veya "quit" yazarak çıkış yapabilirsiniz.
