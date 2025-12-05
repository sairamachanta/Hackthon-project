from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.report import ReportSummary

async def save_report_summary(db: AsyncSession, filename: str, text: str, summary: dict) -> ReportSummary:
    db_report = ReportSummary(
        filename=filename,
        original_text=text,
        summary_json=summary
    )
    db.add(db_report)
    await db.commit()
    await db.refresh(db_report)
    return db_report

async def get_report_summary(db: AsyncSession, report_id: int) -> ReportSummary:
    result = await db.execute(select(ReportSummary).filter(ReportSummary.id == report_id))
    return result.scalars().first()
