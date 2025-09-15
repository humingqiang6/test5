// PlayerInputHandler_1fb6a50cd62b2344.h
// Header file for the player input handler class in Unreal Engine

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "PlayerInputHandler_1fb6a50cd62b2344.generated.h"

UCLASS()
class APlayerInputHandler : public AActor
{
	GENERATED_BODY()
	
public:	
	// Constructor
	APlayerInputHandler();

	// Called every frame
	virtual void Tick(float DeltaTime) override;

	// Called when the game starts or when spawned
	virtual void BeginPlay() override;

	// Setup player input component
	virtual void SetupPlayerInputComponent(class UInputComponent* PlayerInputComponent) override;

protected:
	// Input action handlers
	UFUNCTION()
	void Jump();
	
	UFUNCTION()
	void StopJumping();

	// Input axis handlers
	UFUNCTION()
	void MoveForward(float Value);
	
	UFUNCTION()
	void MoveRight(float Value);
	
	UFUNCTION()
	void Turn(float Rate);
	
	UFUNCTION()
	void LookUp(float Rate);

private:
	// Reference to the player controller
	class APlayerController* PlayerController;
};