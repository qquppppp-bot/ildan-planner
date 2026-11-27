#!/usr/bin/env bash
# 저장소 생성 이후 실행: push → Pages 활성화 → 라이브 200 확인
set -u
REPO="qquppppp-bot/ildan-planner"
cd "$(dirname "$0")"

echo "== remote 설정 =="
git remote remove origin 2>/dev/null || true
git remote add origin "https://github.com/${REPO}.git"

echo "== push =="
git push -u origin main 2>&1 | tail -5

echo "== 저장소 확인 =="
gh api "repos/${REPO}" --jq '{full_name,visibility,default_branch,private}' 2>&1

echo "== Pages 활성화 시도(legacy: main / root) =="
gh api -X POST "repos/${REPO}/pages" -f build_type=legacy -f 'source[branch]=main' -f 'source[path]=/' 2>&1 | head -10

echo "== Pages 상태 =="
gh api "repos/${REPO}/pages" --jq '{status,html_url,cname,source}' 2>&1 | head -10

echo "== 라이브 확인 =="
for i in $(seq 1 30); do
  code=$(curl -s -o /dev/null -w '%{http_code}' -L "https://qquppppp-bot.github.io/ildan-planner/")
  echo "try $i: HTTP $code"
  [ "$code" = "200" ] && break
  sleep 6
done
