// YDXRqxY2YhL9.h
// Player Input Handler Class for Unreal Engine

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "YDXRqxY2YhL9.generated.h"

/**
 * Custom Player Controller class that handles enhanced player input
 */
UCLASS()
class PLAYERINPUTHANDLER_API AYDXRqxY2YhL9 : public APlayerController
{
	GENERATED_BODY()

public:
	AYDXRqxY2YhL9();

protected:
	// Called when the game starts or when spawned
	virtual void BeginPlay() override;

public:
	// Called every frame
	virtual void Tick(float DeltaTime) override;

	// Called to bind functionality to input
	virtual void SetupInputComponent() override;

private:
	// Input handling functions
	UFUNCTION()
	void MoveForward(float Value);

	UFUNCTION()
	void MoveRight(float Value);

	UFUNCTION()
	void Turn(float Value);

	UFUNCTION()
	void LookUp(float Value);

	UFUNCTION()
	void Jump();

	UFUNCTION()
	void StopJumping();
};