from apscheduler.schedulers.blocking import (
    BlockingScheduler
)

from pipeline.pipeline_runner import (
    run_pipeline
)


scheduler = BlockingScheduler()


# Run every 1 hour

scheduler.add_job(
    run_pipeline,
    trigger="interval",
    hours=1
)


if __name__ == "__main__":

    print(
        "Scheduler started..."
    )

    run_pipeline()

    scheduler.start()