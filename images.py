import streamlit as st
from PIL import Image
from io import BytesIO

def image_dashboard():
    st.header("🖼️ Image Upload Dashboard")
    st.write("Upload multiple JPG, JPEG or PNG images to create a gallery.")

    uploads = st.file_uploader(
        "Choose images",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
        key="gallery_upload"
    )

    if uploads:
        st.success(f"{len(uploads)} image(s) uploaded.")
        for start in range(0, len(uploads), 3):
            cols = st.columns(3)
            for col, uploaded in zip(cols, uploads[start:start + 3]):
                try:
                    image = Image.open(BytesIO(uploaded.getvalue()))
                    with col:
                        st.image(image, caption=uploaded.name, use_container_width=True)
                        st.write(f"**Filename:** {uploaded.name}")
                        st.write(f"**Dimensions:** {image.width} × {image.height} px")
                        st.write(f"**File size:** {len(uploaded.getvalue()) / 1024:.2f} KB")
                except Exception:
                    with col:
                        st.error(f"Could not display {uploaded.name}")
    else:
        st.info("No images uploaded yet.")
