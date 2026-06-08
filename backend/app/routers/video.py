from fastapi import APIRouter, Depends, HTTPException, status

from app.models.schemas import FetchVideoRequest, FetchVideoResponse
from app.services.video_service import VideoService

router = APIRouter(prefix="", tags=["video"])


def get_video_service() -> VideoService:
    return VideoService()


@router.post(
    "/fetch-video",
    response_model=FetchVideoResponse,
    status_code=status.HTTP_200_OK,
)
async def fetch_video(
    payload: FetchVideoRequest,
    service: VideoService = Depends(get_video_service),
) -> FetchVideoResponse:
    try:
        direct_url = service.extract_direct_url(str(payload.url))
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to extract video URL",
        ) from exc

    return FetchVideoResponse(video_url=direct_url)
