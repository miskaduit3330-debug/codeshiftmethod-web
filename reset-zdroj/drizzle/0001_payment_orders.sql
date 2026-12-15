CREATE TABLE `payment_orders` (
	`id` int AUTO_INCREMENT NOT NULL,
	`orderReference` varchar(64) NOT NULL,
	`checkoutSessionId` varchar(255) NOT NULL,
	`paymentIntentId` varchar(255),
	`productId` varchar(100) NOT NULL,
	`customerEmail` varchar(320),
	`amount` int NOT NULL,
	`currency` varchar(3) NOT NULL,
	`paymentStatus` enum('pending','paid','failed','cancelled') NOT NULL DEFAULT 'pending',
	`fulfillmentStatus` enum('pending','fulfilled') NOT NULL DEFAULT 'pending',
	`createdAt` timestamp NOT NULL DEFAULT (now()),
	`updatedAt` timestamp NOT NULL DEFAULT (now()) ON UPDATE CURRENT_TIMESTAMP,
	CONSTRAINT `payment_orders_id` PRIMARY KEY(`id`),
	CONSTRAINT `payment_orders_orderReference_unique` UNIQUE(`orderReference`),
	CONSTRAINT `payment_orders_checkoutSessionId_unique` UNIQUE(`checkoutSessionId`),
	CONSTRAINT `payment_orders_paymentIntentId_unique` UNIQUE(`paymentIntentId`)
);
--> statement-breakpoint
CREATE TABLE `processed_stripe_events` (
	`eventId` varchar(255) NOT NULL,
	`eventType` varchar(100) NOT NULL,
	`processedAt` timestamp NOT NULL DEFAULT (now()),
	CONSTRAINT `processed_stripe_events_eventId` PRIMARY KEY(`eventId`)
);
