from datetime import datetime
from io import BytesIO

import qrcode
import requests
import streamlit as st

st.set_page_config(
    page_title="학교축제 방문자 사전 등록",
    page_icon="🎪",
    layout="centered",
)

APPS_SCRIPT_URL = st.secrets.get("APPS_SCRIPT_URL", "").strip()

PURPOSE_OPTIONS = [
    "축제 관람",
    "학생·교직원 가족",
    "학교 관계자",
    "초청 및 업무",
    "공연",
    "기타",
]


def make_qr_png(payload: dict, registered_at: str) -> bytes:
    qr_text = (
        "[학교축제 방문자 사전등록]\n"
        f"학교: {payload['school']}\n"
        f"학번: {payload['student_id']}\n"
        f"이름: {payload['name']}\n"
        f"연락처: {payload['phone']}\n"
        f"방문목적: {payload['purpose']}\n"
        f"등록일시: {registered_at}\n"
        f"상태: {payload['status']}"
    )
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=8,
        border=4,
    )
    qr.add_data(qr_text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    buf = BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


st.title("🎪 학교축제 방문자 사전 등록")
st.caption("등록 완료 시 구글 시트에 저장되며 입장용 QR 코드가 바로 생성됩니다.")

with st.form("visitor_registration_form"):
    school = st.text_input("학교", placeholder="예: OO고등학교 (외부 방문객은 '외부' 등 입력)")
    student_id = st.text_input("학번", placeholder="예: 10215 (해당 없으면 '없음' 입력)")
    name = st.text_input("이름", placeholder="예: 홍길동")
    phone = st.text_input("연락처", placeholder="예: 010-1234-5678")
    purpose = st.selectbox("방문 목적", PURPOSE_OPTIONS, index=0)
    etc_detail = st.text_input("기타 방문 목적 (선택 시 입력)", placeholder="예: 동문 방문, 학부모 참관 등")

    submitted = st.form_submit_button("등록완료", use_container_width=True)

if submitted:
    final_purpose = (
        f"기타 ({etc_detail.strip()})"
        if purpose == "기타" and etc_detail.strip()
        else purpose
    )

    if not school.strip() or not name.strip() or not phone.strip():
        st.warning("학교, 이름, 연락처를 모두 입력해 주세요.")
    elif not APPS_SCRIPT_URL:
        st.error("Streamlit Secrets에 APPS_SCRIPT_URL이 설정되지 않았습니다.")
    else:
        registered_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        payload = {
            "registered_at": registered_at,
            "school": school.strip(),
            "student_id": student_id.strip() if student_id.strip() else "없음",
            "name": name.strip(),
            "phone": phone.strip(),
            "purpose": final_purpose,
            "status": "등록완료",
        }

        with st.spinner("방문자 정보를 저장하고 QR 코드를 생성하는 중입니다..."):
            try:
                res = requests.post(APPS_SCRIPT_URL, json=payload, timeout=15)
                if res.status_code == 200:
                    st.success("등록이 완료되었습니다!")
                    qr_bytes = make_qr_png(payload, registered_at)
                    st.subheader("입장용 QR 코드")
                    st.image(
                        qr_bytes,
                        caption=f"{payload['name']} | {payload['purpose']} | {payload['status']}",
                        width=260,
                    )
                    st.download_button(
                        label="QR 코드 이미지 다운로드",
                        data=qr_bytes,
                        file_name=f"방문자QR_{payload['name']}.png",
                        mime="image/png",
                        use_container_width=True,
                    )
                else:
                    st.error(f"시트 저장 중 오류가 발생했습니다. (HTTP {res.status_code})")
            except requests.RequestException as exc:
                st.error(f"연결 오류가 발생했습니다: {exc}")
