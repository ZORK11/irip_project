"use client";

import { startTransition, useEffect, useState } from "react";
import pageStyles from "../app/mainPage.module.css";
import type { EventResponse } from "@/api/generated";
import styles from "./calendar.module.css";

const DAYS_OF_WEEK = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"];
const MONTHS = [
  "Январь",
  "Февраль",
  "Март",
  "Апрель",
  "Май",
  "Июнь",
  "Июль",
  "Август",
  "Сентябрь",
  "Октябрь",
  "Ноябрь",
  "Декабрь",
];

export default function Calendar({ events }: { events: EventResponse[] }) {
  const [currentDate, setCurrentDate] = useState<Date | null>(null);
  const [selectedDate, setSelectedDate] = useState<Date | null>(null);

  useEffect(() => {
    startTransition(() => {
      const today = new Date();
      setCurrentDate(today);
      setSelectedDate(today);
    });
  }, []);

  if (!currentDate || !selectedDate) {
    return <div>Загрузка календаря...</div>;
  }

  const year = currentDate.getFullYear();
  const month = currentDate.getMonth();
  const daysInMonth = new Date(year, month + 1, 0).getDate();
  const firstDayOfMonth = new Date(year, month, 1).getDay();
  const startOffset = firstDayOfMonth === 0 ? 6 : firstDayOfMonth - 1;
  const weeksCount = Math.ceil((startOffset + daysInMonth) / 7);

  const selectedEvents = events.filter((event) => {
    const eventDate = new Date(event.start_at);
    return (
      eventDate.getFullYear() === selectedDate.getFullYear() &&
      eventDate.getMonth() === selectedDate.getMonth() &&
      eventDate.getDate() === selectedDate.getDate()
    );
  });

  const changeMonth = (monthOffset: number) => {
    const date = new Date(year, month + monthOffset, 1);
    setCurrentDate(date);
    setSelectedDate(date);
  };

  return (
    <>
      <div className={pageStyles.mainPageCalendar}>
        <div className={styles.mainPageCalendarTableContainer}>
          <div className={styles.mainPageCalendarMonthYear}>
            <button
              type="button"
              onClick={() => changeMonth(-1)}
              className={styles.monthYearButton}
            >
              ←
            </button>
            <strong>
              {MONTHS[month]} {year}
            </strong>
            <button
              type="button"
              onClick={() => changeMonth(1)}
              className={styles.monthYearButton}
            >
              →
            </button>
          </div>

          <table className={styles.mainPageCalendarTable}>
            <thead>
              <tr>
                {DAYS_OF_WEEK.map((day) => (
                  <th key={day}>{day}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {Array.from({ length: weeksCount }).map((_, weekIndex) => (
                <tr key={weekIndex}>
                  {Array.from({ length: 7 }).map((_, dayIndex) => {
                    const dayNumber =
                      weekIndex * 7 + dayIndex - startOffset + 1;
                    const isValidDay =
                      dayNumber > 0 && dayNumber <= daysInMonth;
                    const isSelected =
                      selectedDate.getFullYear() === year &&
                      selectedDate.getMonth() === month &&
                      selectedDate.getDate() === dayNumber;
                    const dayEvents = isValidDay
                      ? events.filter((event) => {
                          const eventDate = new Date(event.start_at);
                          return (
                            eventDate.getFullYear() === year &&
                            eventDate.getMonth() === month &&
                            eventDate.getDate() === dayNumber
                          );
                        })
                      : [];

                    return (
                      <td
                        key={dayIndex}
                        className={styles.mainPageCalendarCell}
                      >
                        {isValidDay ? (
                          <button
                            type="button"
                            aria-pressed={isSelected}
                            onClick={() =>
                              setSelectedDate(new Date(year, month, dayNumber))
                            }
                          >
                            {`${dayNumber}${dayEvents.length > 0 ? " ·" : ""}`}
                          </button>
                        ) : null}
                      </td>
                    );
                  })}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div className={pageStyles.mainPageToday}>
        <strong className={pageStyles.mainPageTodayTitle}>
          События{" "}
          {selectedDate.toLocaleDateString("ru-RU", {
            day: "numeric",
            month: "long",
            year: "numeric",
          })}
        </strong>
        {selectedEvents.length === 0 ? (
          <p>В этот день событий нет</p>
        ) : (
          selectedEvents.map((event) => (
            <div key={event.id} className={pageStyles.mainPageTodayItem}>
              <div className={pageStyles.mainPageTodayItemTextContainer}>
                <strong className={pageStyles.mainPageTodayItemTitle}>
                  {event.title}
                </strong>
                <p className={pageStyles.mainPageTodayItemTime}>
                  {new Date(event.start_at).toLocaleTimeString("ru-RU", {
                    hour: "2-digit",
                    minute: "2-digit",
                  })}
                </p>
                {event.description && (
                  <p className={pageStyles.mainPageTodayItemDesc}>
                    {event.description}
                  </p>
                )}
              </div>
            </div>
          ))
        )}
      </div>
    </>
  );
}
