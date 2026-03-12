import streamlit as st
import pandas as pd
if 'df_hotels' not in st.session_state:
    hotel_data = [
        {'ID': 'KS-001', 'Tên': 'Capella Hanoi', 'Địa Điểm': 'Hà Nội', 'Giá': 650, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-002', 'Tên': 'Sofitel Legend Metropole', 'Địa Điểm': 'Hà Nội', 'Giá': 350, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-003', 'Tên': 'Amanoi Ninh Thuan', 'Địa Điểm': 'Ninh Thuận', 'Giá': 1200, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-004', 'Tên': 'Six Senses Ninh Van Bay', 'Địa Điểm': 'Nha Trang', 'Giá': 900, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-005', 'Tên': 'Regent Phu Quoc', 'Địa Điểm': 'Phú Quốc', 'Giá': 550, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '15:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-006', 'Tên': 'Park Hyatt Saigon', 'Địa Điểm': 'TP.HCM', 'Giá': 320, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-007', 'Tên': 'InterContinental Danang', 'Địa Điểm': 'Đà Nẵng', 'Giá': 500, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '15:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-008', 'Tên': 'JW Marriott Phu Quoc', 'Địa Điểm': 'Phú Quốc', 'Giá': 400, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '15:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-009', 'Tên': 'Zannier Bãi San Hô', 'Địa Điểm': 'Phú Yên', 'Giá': 550, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-010', 'Tên': 'Four Seasons The Nam Hai', 'Địa Điểm': 'Hội An', 'Giá': 700, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-011', 'Tên': 'The Reverie Saigon', 'Địa Điểm': 'TP.HCM', 'Giá': 300, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-012', 'Tên': 'Anantara Quy Nhon Villas', 'Địa Điểm': 'Quy Nhơn', 'Giá': 580, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-013', 'Tên': 'Banyan Tree Lăng Cô', 'Địa Điểm': 'Huế', 'Giá': 450, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-014', 'Tên': 'Azerai La Residence', 'Địa Điểm': 'Huế', 'Giá': 250, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 4},
        {'ID': 'KS-015', 'Tên': 'Hôtel de la Coupole', 'Địa Điểm': 'Sapa', 'Giá': 180, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-016', 'Tên': 'Vinpearl Landmark 81', 'Địa Điểm': 'TP.HCM', 'Giá': 220, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-017', 'Tên': 'InterContinental Hanoi Landmark72', 'Địa Điểm': 'Hà Nội', 'Giá': 190, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-018', 'Tên': 'Caravelle Saigon', 'Địa Điểm': 'TP.HCM', 'Giá': 150, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 4},
        {'ID': 'KS-019', 'Tên': 'Alma Resort Cam Ranh', 'Địa Điểm': 'Khánh Hòa', 'Giá': 200, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-020', 'Tên': 'Avana Retreat', 'Địa Điểm': 'Mai Châu', 'Giá': 350, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-021', 'Tên': 'The Anam Cam Ranh', 'Địa Điểm': 'Khánh Hòa', 'Giá': 220, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-022', 'Tên': 'Melia Ba Vi Mountain', 'Địa Điểm': 'Hà Nội', 'Giá': 170, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 4},
        {'ID': 'KS-023', 'Tên': 'Azerai Can Tho', 'Địa Điểm': 'Cần Thơ', 'Giá': 250, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 4},
        {'ID': 'KS-024', 'Tên': 'La Vela Saigon Hotel', 'Địa Điểm': 'TP.HCM', 'Giá': 120, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-025', 'Tên': 'Fusion Resort Cam Ranh', 'Địa Điểm': 'Khánh Hòa', 'Giá': 300, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-026', 'Tên': 'Pullman Danang', 'Địa Điểm': 'Đà Nẵng', 'Giá': 160, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-027', 'Tên': 'Silk Sense Hoi An', 'Địa Điểm': 'Hội An', 'Giá': 140, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 4},
        {'ID': 'KS-028', 'Tên': 'Tia Wellness Resort', 'Địa Điểm': 'Đà Nẵng', 'Giá': 400, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-029', 'Tên': 'Potique Hotel', 'Địa Điểm': 'Nha Trang', 'Giá': 130, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5},
        {'ID': 'KS-030', 'Tên': 'Sheraton Saigon', 'Địa Điểm': 'TP.HCM', 'Giá': 180, 'Status': 'Trống', 'Khách': [], 'Số lượng': 100, 'Check-in': '14:00', 'Check-out': '12:00', 'Rating': 5}
]
    st.session_state.df_hotels = pd.DataFrame(hotel_data)
if 'cart' not in st.session_state:
    st.session_state.cart = []
st.set_page_config(page_title='Luxury Hotel Cute UI', layout='wide')
st.title('🏨 LUXURY HOTEL MANAGEMENT ✨')
choice = st.sidebar.selectbox('Menu Điều Hướng', ['📊 Danh sách', '📝 Đặt phòng', '🛒 Giỏ hàng', '💰 Trả phòng', '⚙️ Admin Console'])
if choice == '📊 Danh sách':
    st.subheader('📊 Trạng thái phòng hiện tại')
    df_disp = st.session_state.df_hotels.copy()
    df_disp['Khách'] = df_disp['Khách'].apply(lambda x: ', '.join(x) if x else '-')
    st.dataframe(df_disp, use_container_width=True)
elif choice == '📝 Đặt phòng':
    st.subheader('📝 Đăng ký & Thêm vào Giỏ hàng')
    h_name = st.selectbox('Chọn khách sạn', st.session_state.df_hotels['Tên'])
    idx = st.session_state.df_hotels.index[st.session_state.df_hotels['Tên'] == h_name][0]
    st.metric('Phòng trống', f'{st.session_state.df_hotels.at[idx, 'Số lượng']}/100')
    with st.form('booking_form'):
        g_name = st.text_input('Tên khách hàng')
        nights = st.number_input('Số đêm ở', min_value=1, value=1)
        estimated = nights * st.session_state.df_hotels.at[idx, 'Giá']
        st.info(f'💰 Dự kiến: ${estimated}')
        if st.form_submit_button('✨ Thêm vào giỏ'):
            st.session_state.cart.append({'Hotel': h_name, 'Guest': g_name, 'Nights': nights, 'Price': st.session_state.df_hotels.at[idx, 'Giá']})
            st.success('Đã thêm vào giỏ!')
elif choice == '🛒 Giỏ hàng':
    st.subheader('🛒 Giỏ hàng của bạn')
    if not st.session_state.cart:
        st.write('Giỏ hàng trống.')
    else:
        total = 0
        for i, item in enumerate(st.session_state.cart):
            item_cost = item['Nights'] * item['Price']
            total += item_cost
            st.write(f'{i+1}. {item['Hotel']} - {item['Guest']} ({item['Nights']} đêm) -> **${item_cost}**')
        st.write(f'### 💰 Tổng cộng: ${total}')
        if st.button('✅ Xác nhận đặt tất cả'):
            for item in st.session_state.cart:
                idx = st.session_state.df_hotels.index[st.session_state.df_hotels['Tên'] == item['Hotel']][0]
                st.session_state.df_hotels.at[idx, 'Khách'].append(item['Guest'])
                st.session_state.df_hotels.at[idx, 'Số lượng'] -= 1
                st.session_state.df_hotels.at[idx, 'Status'] = 'HẾT PHÒNG' if st.session_state.df_hotels.at[idx, 'Số lượng'] == 0 else 'Còn phòng'
            st.session_state.cart = []
            st.success('Thành công!')
            st.balloons()
            st.rerun()
elif choice == '💰 Trả phòng':
    st.subheader('💰 Thanh toán & Trả phòng')
    with st.form('checkout'):
        h_name = st.selectbox('Khách sạn', st.session_state.df_hotels['Tên'])
        g_name = st.text_input('Tên khách')
        nights = st.number_input('Số đêm thực tế', min_value=1, value=1)
        if st.form_submit_button('Thanh toán'):
            idx = st.session_state.df_hotels.index[st.session_state.df_hotels['Tên'] == h_name][0]
            if g_name in st.session_state.df_hotels.at[idx, 'Khách']:
                st.session_state.df_hotels.at[idx, 'Khách'].remove(g_name)
                st.session_state.df_hotels.at[idx, 'Số lượng'] += 1
                st.session_state.df_hotels.at[idx, 'Status'] = 'Trống' if st.session_state.df_hotels.at[idx, 'Số lượng'] == 100 else 'Còn phòng'
                st.warning(f'Bill: ${nights * st.session_state.df_hotels.at[idx, 'Giá']}')
                st.rerun()
            else: st.error('Không tìm thấy khách!')
elif choice == '⚙️ Admin Console':
    st.subheader('⚙️ Bảng điều khiển Quản trị')
    search_id = st.text_input('Nhập Hotel ID:')
    if search_id:
        res = st.session_state.df_hotels[st.session_state.df_hotels['ID'] == search_id]
        st.write(res if not res.empty else 'Không tìm thấy ID!')
    if st.button('🔥 Thanh lọc Ratings < 5'):
        st.session_state.df_hotels = st.session_state.df_hotels[st.session_state.df_hotels['Rating'] >= 5].reset_index(drop=True)
        st.warning('Đã xóa khách sạn không đạt chuẩn!')
        st.rerun()
    if st.button('📥 Xuất dữ liệu ra Excel'):
        df_hotels_to_save = st.session_state.df_hotels.copy()
        df_hotels_to_save['Khách'] = df_hotels_to_save['Khách'].apply(lambda x: ', '.join(x) if x else '')
        df_hotels_to_save.to_excel('He_Thong_V11_Backup_8508.xlsx', index=False)
        st.success('✔️ Đã lưu toàn bộ dữ liệu khách sạn vào file He_Thong_V11_Backup_8508.xlsx!')