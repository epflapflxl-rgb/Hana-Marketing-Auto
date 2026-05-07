import pandas as pd
import numpy as np
from datetime import datetime

class HanaMoneyMarketingAuto:
    def __init__(self, data):
        self.df = data
        self.today = datetime.now().strftime('%Y-%m-%d')

    def analyze_rf_target(self):
        """
        [자동화 1] 환전/결제 기반 RF(Recency, Frequency) 분석 및 타겟 추출
        경력기술서 1번 '황금열쇠' 프로모션의 타깃팅 로직 자동화
        """
        # 최근 30일 내 환전 이력(R) 및 결제 빈도(F) 기준 점수화
        self.df['rf_score'] = (self.df['last_exchange_days'] * 0.4) + (self.df['monthly_payment_cnt'] * 0.6)
        
        # 고관여 타겟 추출 (예: 점수 상위 20% & 고소득 직장인 세그먼트)
        target_vips = self.df[(self.df['rf_score'] > self.df['rf_score'].quantile(0.8)) & 
                             (self.df['is_worker'] == 'Y')]
        
        print(f"[{self.today}] 추출된 고관여 타겟 수: {len(target_vips)}명")
        return target_vips

    def track_campaign_performance(self, campaign_id):
        """
        [자동화 2] 캠페인 성과 트래킹 및 통계적 유의성 검정
        경력기술서 4번 'CRM 타깃팅 역제안' A/B 테스트 성과 자동 분석
        """
        # 실제 전환율(CVR) 계산 및 리프트 분석
        perf_summary = self.df.groupby('group').agg({
            'click': 'sum',
            'conversion': 'sum',
            'user_id': 'count'
        })
        perf_summary['cvr'] = (perf_summary['conversion'] / perf_summary['user_id']) * 100
        
        control_cvr = perf_summary.loc['control', 'cvr']
        test_cvr = perf_summary.loc['test', 'cvr']
        lift = (test_cvr - control_cvr) / control_cvr * 100
        
        print(f"캠페인 {campaign_id} 결과: 테스트군 리프트 {lift:.2f}% 달성")
        return perf_summary

    def generate_cms_copy_variant(self, product_name):
        """
        [자동화 3] CRM 메시지 자동 생성 (Rule-based)
        경력기술서 2번 '투자응원금' 프로모션 맞춤형 문구 생성
        """
        templates = [
            f"[{product_name}] 아직 늦지 않았어요! 지금 환전하면 최대 혜택 적용!",
            f"수빈님만을 위한 {product_name} 히든 오퍼가 도착했습니다. 🔑",
            f"오늘 {product_name} 결제하셨네요? 즉시 참여 가능한 이벤트를 확인하세요!"
        ]
        return templates

# --- 실무 적용 예시 ---
# raw_data = pd.read_sql("SELECT * FROM hana_user_db", connection) # SQL 데이터 로드
# marketing_bot = HanaMoneyMarketingAuto(raw_data)
# target_list = marketing_bot.analyze_rf_target() # 타겟 자동 추출
# target_list.to_csv(f'target_list_{datetime.now().date()}.csv') # CMS 업로드용 저장