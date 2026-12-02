"use client"; // Обязательно для Next.js App Router, так как используется useState

import { startTransition, useEffect, useState } from "react";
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

export default function Calendar() {
  const [currentDate, setCurrentDate] = useState<Date | null>(null);

  useEffect(() => {
    startTransition(() => {
      setCurrentDate(new Date());
    });
  }, []);

  // 3. Пока дата загружается, можно показать пустой блок или скелетон
  if (!currentDate) {
    return <div>Загрузка календаря...</div>;
  }

  const year = currentDate.getFullYear();
  const month = currentDate.getMonth(); // от 0 (Январь) до 11 (Декабрь)

  // 1. Трюк с нулевым днём: получаем последний день текущего месяца (28, 29, 30 или 31)
  const daysInMonth = new Date(year, month + 1, 0).getDate();

  // 2. Узнаём день недели 1-го числа (в JS: 0 — это Вс, 1 — Пн ... 6 — Сб)
  const firstDayOfMonth = new Date(year, month, 1).getDay();
  // Корректируем под привычную неделю с понедельника (Пн = 0 ... Вс = 6)
  const startOffset = firstDayOfMonth === 0 ? 6 : firstDayOfMonth - 1;

  // 3. Собираем плоский массив всех ячеек (пустые в начале + сами числа)
  const totalSlots = startOffset + daysInMonth;
  const weeksCount = Math.ceil(totalSlots / 7); // Иногда в месяце 5 недель, а иногда 6!

  const prevMonth = () => setCurrentDate(new Date(year, month - 1, 1));
  const nextMonth = () => setCurrentDate(new Date(year, month + 1, 1));

  return (
    <div className={styles.mainPageCalendarTableContainer}>
      {/* Шапка с переключением */}
      <div className={styles.mainPageCalendarMonthYear}>
        <button onClick={prevMonth} className={styles.monthYearButton}>
          ←
        </button>
        <strong>
          {MONTHS[month]} {year}
        </strong>
        <button onClick={nextMonth} className={styles.monthYearButton}>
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
                // Вычисляем реальное число месяца с учётом сдвига
                const dayNumber = weekIndex * 7 + dayIndex - startOffset + 1;
                const isValidDay = dayNumber > 0 && dayNumber <= daysInMonth;

                return (
                  <td key={dayIndex} className={styles.mainPageCalendarCell}>
                    {isValidDay ? dayNumber : ""}
                  </td>
                );
              })}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
