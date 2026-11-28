import pandas as pd


def 정제(df):
    # 1) 점수가 비어 있거나 공백뿐인 행 삭제
    점수_문자열 = df["점수"].astype("string").str.strip()
    점수_있음 = 점수_문자열.notna() & 점수_문자열.ne("")
    df = df.loc[점수_있음].copy()
    print(f"1단계 점수 빈칸 삭제 후: {len(df)}행")

    # 2) 모든 열의 값이 같은 행은 첫 번째 행만 유지
    df = df.drop_duplicates()
    print(f"2단계 중복 삭제 후: {len(df)}행")

    # 3) 반과 과목의 앞뒤 공백 제거
    for 열 in ["반", "과목"]:
        df[열] = df[열].astype("string").str.strip()
    print(f"3단계 공백 제거 후: {len(df)}행")

    # 4) 0~100 범위의 정수 점수만 유지
    점수 = pd.to_numeric(df["점수"], errors="coerce")
    범위_안_점수 = 점수.where(점수.between(0, 100))
    유효한_행 = 범위_안_점수 % 1 == 0
    df = df.loc[유효한_행].copy()
    df["점수"] = 범위_안_점수.loc[유효한_행].astype(int)
    print(f"4단계 점수 범위 및 정수 검사 후: {len(df)}행")

    return df



# ① 필터링
def 수학_필터링(df):
    return df[df["과목"] == "수학"]


if __name__ == "__main__":
    df = 정제(pd.read_csv("scores_2026.csv"))
    수학_df = 수학_필터링(df)
    print("\n① 수학 행 수:", len(수학_df))


# ② 그룹화
def 반별평균(df, 기준="반"):
    return df.groupby(기준)["점수"].mean()


if __name__ == "__main__":
    print("\n② 반별 평균")
    print(반별평균(df))

    print("\n과목·반별 평균")
    print(반별평균(df, ["과목", "반"]))


# ③ 통계
def 반별통계(df):
    return df.groupby("반")["점수"].agg(
        ["count", "mean", "median", "max"]
    ).round(2)


if __name__ == "__main__":
    print("\n③ 반별 개수·평균·중앙값·최댓값")
    print(반별통계(df))