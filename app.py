from __future__ import annotations
import io
import os
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Islamic Art Visual Similarity Search", page_icon="🏺", layout="wide")

st.title("Islamic Art Visual Similarity Search")
st.write("ابحث عن القطع الفنية الإسلامية المتشابهة بصريًا عبر مجموعات المتاحف الستة، باستخدام DINOv2 للخصائص العامة والمحلية للصورة.")
st.caption("درجات التشابه مخصصة لترتيب النتائج وليست احتمالات أو إثباتًا لوحدة القالب أو الورشة أو الأصل التاريخي.")

# Render a visible page before importing optional/heavier application dependencies.
st.caption("حالة التطبيق: بدأت الواجهة بنجاح.")

try:
    import pandas as pd
    from PIL import Image
except Exception as exc:
    st.error("تعذر تحميل مكتبات الواجهة المطلوبة.")
    st.exception(exc)
    st.stop()


ROOT_DIR = Path(__file__).resolve().parent
INDEX_DIR = Path(os.getenv("ISLAMIC_ART_INDEX_DIR", ROOT_DIR / "data" / "index"))
METADATA_PATH = INDEX_DIR / "islamic_museum_metadata.csv"
FEATURE_DIR = INDEX_DIR / "features"

# Do not download or extract the 114 MB index during the initial page render.
if not METADATA_PATH.is_file() or not FEATURE_DIR.is_dir():
    st.info("واجهة التطبيق جاهزة. يلزم تجهيز قاعدة بيانات القطع الفنية قبل إجراء البحث لأول مرة.")
    st.write("حجم ملف قاعدة البيانات المضغوط نحو 114 ميجابايت، وسيتم تنزيله وفك ضغطه عند طلبك فقط.")
    if st.button("تحميل وتجهيز قاعدة بيانات البحث", type="primary"):
        try:
            from src.index_loader import ensure_index
            with st.spinner("جارٍ تنزيل قاعدة البيانات وفك ضغطها. قد تستغرق العملية عدة دقائق..."):
                INDEX_DIR = ensure_index()
            st.success("اكتمل تجهيز قاعدة البيانات.")
            st.rerun()
        except Exception as exc:
            st.error(f"تعذر تجهيز فهرس البحث: {type(exc).__name__}: {exc}")
    st.stop()



@st.cache_data(show_spinner=False)
def get_index_metadata(path_text: str, modified_time: float) -> pd.DataFrame:
    return load_metadata(Path(path_text))

if not METADATA_PATH.is_file() or not FEATURE_DIR.is_dir():
    st.warning("فهرس البحث لم يُضف إلى بيئة التطبيق بعد.")
    st.markdown("يحتاج التطبيق إلى ملف البيانات الوصفية islamic_museum_metadata.csv ومجلد features الذي يحتوي على ملفات DINOv2 بصيغة <uid>.npz. تُجهّز هذه الملفات من مخرجات Notebook على Kaggle. لا تُرفع صور المتاحف أو أوزان النماذج الثقيلة إلى مستودع GitHub.")
    st.code("data/index/islamic_museum_metadata.csv\ndata/index/features/<uid>.npz")
    st.stop()

try:
    from src.similarity_search import load_metadata, search_similar_artworks
    metadata = get_index_metadata(str(METADATA_PATH), METADATA_PATH.stat().st_mtime)
except Exception as exc:
    st.error(f"تعذر قراءة فهرس البيانات: {exc}")
    st.stop()

with st.sidebar:
    st.subheader("حالة الفهرس")
    st.metric("السجلات الإسلامية", f"{len(metadata):,}")
    st.metric("المتاحف الموجودة في الفهرس", metadata["museum"].nunique())
    st.caption("يشمل البحث كل سجل له ملف خصائص DINOv2 صالح.")

uploaded = st.file_uploader("ارفع صورة القطعة الفنية المراد البحث عن نظائرها", type=["jpg", "jpeg", "png", "webp"])
if uploaded is not None:
    try:
        query_image = Image.open(io.BytesIO(uploaded.getvalue())).convert("RGB")
        st.image(query_image, caption="صورة البحث", width=260)
    except Exception as exc:
        st.error(f"تعذر فتح الصورة: {exc}")
        st.stop()

    if st.button("ابدأ البحث عن القطع المتشابهة", type="primary"):
        try:
            from src.dinov2_engine import embed_query_image, load_dinov2_model

            @st.cache_resource(show_spinner="تحميل نموذج DINOv2 لأول مرة...")
            def get_model():
                return load_dinov2_model()

            model, device = get_model()
            with st.spinner("استخراج خصائص الصورة ومقارنتها بجميع السجلات المفهرسة..."):
                query_global, query_local = embed_query_image(query_image, model, device)
                results, stats = search_similar_artworks(query_global=query_global, query_local=query_local, metadata=metadata, feature_dir=FEATURE_DIR, chunk_size=64)
            st.session_state["similarity_results"] = results
            st.session_state["similarity_stats"] = stats
        except Exception as exc:
            st.error(f"تعذر تنفيذ البحث: {exc}")

if "similarity_results" in st.session_state:
    results = st.session_state["similarity_results"]
    stats = st.session_state["similarity_stats"]
    st.subheader("ملخص البحث")
    c1, c2, c3 = st.columns(3)
    c1.metric("السجلات المفهرسة", f"{stats['metadata_records']:,}")
    c2.metric("القطع التي تمت مقارنتها", f"{stats['compared']:,}")
    c3.metric("خصائص غير متاحة أو غير صالحة", f"{stats['missing_features'] + stats['malformed_features']:,}")
    st.caption("ترتيب النتائج يجمع 60% للتشابه العام و40% للتشابه المحلي، وفق منهج الدفتر البحثي.")

    museum_options = sorted(results["museum"].dropna().astype(str).unique().tolist())
    selected_museums = st.multiselect("تصفية النتائج حسب المتحف", museum_options, default=museum_options)
    visible = results[results["museum"].astype(str).isin(selected_museums)].copy()
    visible["combined_score_percent"] = visible["combined_similarity"] * 100
    visible["global_score_percent"] = visible["global_similarity"] * 100
    visible["local_score_percent"] = visible["local_similarity"] * 100

    st.subheader(f"النتائج المرتبة ({len(visible):,})")
    display_columns = ["museum", "title", "date", "place_of_origin", "combined_score_percent", "global_score_percent", "local_score_percent", "object_url"]
    display_columns = [col for col in display_columns if col in visible.columns]
    st.dataframe(visible[display_columns], use_container_width=True, hide_index=True, column_config={
        "museum": "المتحف", "title": "اسم القطعة", "date": "التاريخ", "place_of_origin": "المنشأ المسجل",
        "combined_score_percent": st.column_config.NumberColumn("درجة الترتيب المركبة", format="%.2f"),
        "global_score_percent": st.column_config.NumberColumn("التشابه العام", format="%.2f"),
        "local_score_percent": st.column_config.NumberColumn("التشابه المحلي", format="%.2f"),
        "object_url": st.column_config.LinkColumn("سجل المتحف"),
    })
    st.download_button("تنزيل جميع النتائج الظاهرة بصيغة CSV", data=visible.to_csv(index=False).encode("utf-8-sig"), file_name="islamic_art_similarity_results.csv", mime="text/csv")

    st.subheader("معاينة أفضل النتائج")
    preview = visible.head(12)
    for start in range(0, len(preview), 3):
        columns = st.columns(3)
        for column, (_, row) in zip(columns, preview.iloc[start : start + 3].iterrows()):
            with column:
                image_url = str(row.get("image_url", "")).strip()
                if image_url.startswith(("https://", "http://")):
                    st.image(image_url, use_container_width=True)
                st.markdown(f"**{row.get('title', 'Untitled')}**")
                st.caption(str(row.get("museum", "")))
                st.write(f"درجة الترتيب: {float(row.get('combined_similarity', 0.0)) * 100:.2f}")
                object_url = str(row.get("object_url", "")).strip()
                if object_url.startswith(("https://", "http://")):
                    st.markdown(f"[فتح سجل القطعة في موقع المتحف]({object_url})")
else:
    st.info("ارفع صورة للبدء. يعتمد التطبيق على فهرس DINOv2 الجاهز ولا يعيد جمع مجموعات المتاحف عند كل بحث.")
