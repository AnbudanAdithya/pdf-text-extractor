# PDF Precision Text Extractor

A document intelligence utility designed to optimize complex academic and corporate PDFs for LLM ingestion. It performs precision coordinate-based reconstruction to strip graphical noise while preserving structural integrity.

## 🎯 Strategic Context
Academic journals and corporate reports (e.g., HBR, McKinsey) are often bloated with high-resolution graphics, background vectors, and complex metadata. This "visual noise" creates significant friction for Large Language Models (LLMs), leading to increased token consumption and decreased accuracy in RAG systems.

## ⚙️ Technical Workflow
Unlike standard text extractors that can cause layout overlaps, this tool utilizes precision coordinate mapping. It dissects the original document's pixel-origins (X, Y) and re-prints the text onto a fresh, standard canvas using built-in fonts. This eliminates the need for embedded font data, drastically reducing the file footprint.

## ✨ Key Features
* **Precision Coordinate Mapping:** Maps every character to its original location to prevent column and sidebar overlapping.
* **Semantic Normalization:** Automatically converts specialized typography (smart quotes, ligatures) into LLM-friendly ASCII text.
* **Footprint Optimization:** Achieves up to 99% reduction in file size (e.g., 8MB to ~22KB) by stripping all non-semantic binary data.
* **Zero-Install Deployment:** Packaged as a standalone Windows executable for immediate operational use.

## 🛠️ Built With
* **Python 3.12**
* **PyMuPDF (fitz):** For high-fidelity coordinate analysis.
* **Tkinter:** Custom Gold/Dark themed GUI for professional UX.

## 📈 Operational Impact
Developed to streamline MBA research workflows by preparing large-scale document sets for AI-driven synthesis. This tool ensures data purity, reducing processing overhead and optimizing token economy for long-context analysis.

## License
Distributed under the MIT License. See `LICENSE` for more information.

---
## 📬 Let's Connect

* **LinkedIn:** [S Adithya](https://www.linkedin.com/in/s-adithya-918009294/)
* **GitHub:** [@AnbudanAdithya](https://github.com/AnbudanAdithya)
* **Substack:** [Adithya's Musings](https://substack.com/@adithya05)
* **Email:** `adithyas0503@gmail.com`

---
*Built with 💛 by Adithya*