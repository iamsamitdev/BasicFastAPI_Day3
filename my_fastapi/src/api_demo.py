import httpx
import asyncio
import time
from fastapi import FastAPI

app = FastAPI()

# --- ส่วนที่เพิ่มมา: สร้าง API จำลองความช้าเองเลย ---
@app.get("/fake-delay/{seconds}")
async def fake_delay(seconds: int):
    # จำลองการทำงานช้าๆ ด้วยการหลับ
    await asyncio.sleep(seconds)
    return {"message": f"I slept for {seconds} seconds"}

# URL ที่เราจะยิง (ยิงเข้าหาตัวเองที่ localhost)
# ตรวจสอบ Port ให้ตรงกับตอนรัน (ปกติคือ 8000)
LOCAL_DELAY_URL = "http://localhost:8000/fake-delay/2"

# ---------------------------------------------------
# แบบที่ 1: พื้นฐาน (Basic Async Call)
# ---------------------------------------------------
@app.get("/simple-call")
async def simple_call():
    start_time = time.time()
    
    # 1. เปิดใช้งาน AsyncClient (เหมือนเปิด Browser)
    async with httpx.AsyncClient() as client:
        # 2. ยิง Request และ 'await' (พักรอแบบไม่บล็อก)
        print("Commencing request...")
        response = await client.get(LOCAL_DELAY_URL)
        print("Request finished!")
        
    process_time = time.time() - start_time
    return {
        "status": response.status_code,
        "data": response.json(),
        "time_taken": f"{process_time:.2f} seconds"
    }

# ---------------------------------------------------
# แบบที่ 2: ขั้นเทพ (Concurrency with asyncio.gather)
# ---------------------------------------------------
@app.get("/concurrent-call")
async def concurrent_call():
    start_time = time.time()
    
    async with httpx.AsyncClient() as client:
        print("Firing 3 requests at the same time! 🚀")
        
        # 1. สร้าง Task ไว้ก่อน (ยังไม่ await ทีละบรรทัด)
        # เหมือนสั่งลูกน้อง 3 คนให้ออกไปทำงานพร้อมกัน
        task1 = client.get(LOCAL_DELAY_URL) # รอ 2 วิ
        task2 = client.get(LOCAL_DELAY_URL) # รอ 2 วิ
        task3 = client.get(LOCAL_DELAY_URL) # รอ 2 วิ
        
        # 2. ใช้ asyncio.gather เพื่อรอรับผลทั้งหมดพร้อมกัน
        # ถ้าเขียนแบบ Synchronous ปกติ ต้องรอ 2+2+2 = 6 วินาที
        # แต่แบบนี้จะใช้เวลาแค่ประมาณ 2 วินาทีนิดๆ (เท่ากับอันที่ช้าที่สุด)
        responses = await asyncio.gather(task1, task2, task3)
        
    process_time = time.time() - start_time
    
    return {
        "results": [r.status_code for r in responses],
        "message": "We called 3 APIs (2s each).",
        "total_time_taken": f"{process_time:.2f} seconds" # สังเกตเวลาตรงนี้ครับ!
    }